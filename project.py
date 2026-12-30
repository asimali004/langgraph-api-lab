"""Incident Triage Lab: synthetic, recommendation-only LangGraph workflow."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import operator
from dataclasses import dataclass, field
from typing import Annotated, Literal, TypedDict

# Set before importing any framework. No provider clients are used.
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

# All incidents are fictional; values resemble service-level diagnostics only.
INCIDENTS = {
    "queue-backlog": {"incident_id": "INC-101", "error_rate": 0.015, "queue_depth": 310,
                      "deploy_changed": False, "telemetry_complete": True},
    "deployment-regression": {"incident_id": "INC-102", "error_rate": 0.19, "queue_depth": 42,
                              "deploy_changed": True, "telemetry_complete": True},
    "missing-signals": {"incident_id": "INC-103", "error_rate": 0.12, "queue_depth": 17,
                        "deploy_changed": True, "telemetry_complete": False},
}

class Evidence(TypedDict):
    source: str
    value: str
    available: bool

class TriageState(TypedDict, total=False):
    incident_id: str
    error_rate: float
    queue_depth: int
    deploy_changed: bool
    telemetry_complete: bool
    evidence: Annotated[list[Evidence], operator.add]
    risk: Literal["routine", "high", "unknown"]
    recommendation: str
    decision: Literal["not_required", "approved", "declined", "deferred"]
    record_id: str
    outcome: str

def validate_incident(incident: dict) -> dict:
    required = {"incident_id", "error_rate", "queue_depth", "deploy_changed", "telemetry_complete"}
    if set(incident) != required:
        raise ValueError(f"incident fields must be exactly {sorted(required)}")
    if not isinstance(incident["incident_id"], str) or not incident["incident_id"].strip():
        raise ValueError("incident_id must be nonempty")
    if type(incident["error_rate"]) not in (int,float) or not 0 <= incident["error_rate"] <= 1:
        raise ValueError("error_rate must lie between 0 and 1")
    if type(incident["queue_depth"]) is not int or incident["queue_depth"] < 0:
        raise ValueError("queue_depth must be a nonnegative integer")
    if any(type(incident[k]) is not bool for k in ("deploy_changed","telemetry_complete")):
        raise ValueError("deploy_changed and telemetry_complete must be booleans")
    return dict(incident)

@dataclass
class RecommendationLedger:
    """A process-local idempotent recommendation log, not an action executor."""
    records: dict[str, dict] = field(default_factory=dict)

    def record(self, state: TriageState) -> str:
        # Canonical key ignores parallel branch arrival order.
        evidence = sorted(state["evidence"], key=lambda e: e["source"])
        payload = {"incident_id": state["incident_id"], "evidence": evidence,
                   "risk": state["risk"], "recommendation": state["recommendation"]}
        key = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",",":")).encode()).hexdigest()[:20]
        self.records.setdefault(key, payload)
        return key

def collect_telemetry(state: TriageState) -> dict:
    return {"evidence": [{"source": "telemetry", "available": state["telemetry_complete"],
                          "value": f"error_rate={state['error_rate']:.3f}; queue={state['queue_depth']}"}]}

def collect_deploy(state: TriageState) -> dict:
    return {"evidence": [{"source": "change_log", "available": True,
                          "value": "recent deploy" if state["deploy_changed"] else "no recent deploy"}]}

def assess(state: TriageState) -> dict:
    sources = {e["source"]:e for e in state["evidence"]}
    if set(sources) != {"telemetry","change_log"} or not all(e["available"] for e in sources.values()):
        return {"risk":"unknown","recommendation":"Request missing telemetry; do not recommend changes."}
    if state["error_rate"] >= 0.10 and state["deploy_changed"]:
        return {"risk":"high","recommendation":"Ask an operator to evaluate rollback in a separate runbook."}
    if state["queue_depth"] >= 100:
        return {"risk":"routine","recommendation":"Inspect queue consumer capacity and backlog trend."}
    return {"risk":"routine","recommendation":"Observe service health and compare the baseline."}

def route(state: TriageState) -> str:
    return {"high":"approval","unknown":"defer","routine":"routine"}[state["risk"]]

def approve_node(state: TriageState) -> dict:
    # No side effects before interrupt: this node starts again on resume.
    answer = interrupt({"incident_id":state["incident_id"],"proposed":state["recommendation"],
                        "question":"Approve recording this recommendation, not executing an operational action?"})
    if type(answer) is not bool:
        raise ValueError("approval must be boolean")
    return {"decision":"approved" if answer else "declined"}

def defer(_: TriageState) -> dict:
    return {"decision":"deferred","outcome":"needs_evidence","record_id":""}

def routine(_: TriageState) -> dict:
    return {"decision":"not_required"}

def build_workflow(ledger: RecommendationLedger | None = None):
    ledger = ledger if ledger is not None else RecommendationLedger()
    def record(state:TriageState) -> dict:
        if state["decision"] == "declined":
            return {"outcome":"declined","record_id":""}
        return {"outcome":"recommendation_recorded","record_id":ledger.record(state)}
    graph = StateGraph(TriageState)
    for name, fn in [("telemetry",collect_telemetry),("changes",collect_deploy),
                     ("assess",assess),("approval",approve_node),("routine",routine),
                     ("defer",defer),("record",record)]:
        graph.add_node(name,fn)
    graph.add_edge(START,"telemetry")
    graph.add_edge(START,"changes")
    graph.add_edge(["telemetry","changes"],"assess")
    graph.add_conditional_edges("assess",route,{"approval":"approval","routine":"routine","defer":"defer"})
    graph.add_edge("approval","record")
    graph.add_edge("routine","record")
    graph.add_edge("record",END)
    graph.add_edge("defer",END)
    return graph.compile(checkpointer=InMemorySaver()),ledger

def configuration(thread_id: str) -> dict:
    return {"configurable":{"thread_id":thread_id}}

def start_triage(graph, incident: dict, thread_id: str):
    return graph.invoke({**validate_incident(incident),"evidence":[]},configuration(thread_id))

def resume_triage(graph, thread_id: str, approved: bool):
    if type(approved) is not bool:
        raise ValueError("approval must be boolean")
    return graph.invoke(Command(resume=approved),configuration(thread_id))

def summarize(result: dict) -> dict:
    return {**{k:result.get(k) for k in ("incident_id","risk","recommendation","decision","outcome","record_id")},
            "evidence_sources":sorted(e["source"] for e in result.get("evidence",[])),
            "awaiting_approval":bool(result.get("__interrupt__"))}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case",choices=[*INCIDENTS,"all"],default="all")
    parser.add_argument("--approval",choices=["approve","decline","pause"],default="pause")
    parser.add_argument("--replay",action="store_true",help="Re-run the same synthetic incident in a distinct thread to demonstrate recording idempotency.")
    args=parser.parse_args()
    graph,ledger=build_workflow()
    names=list(INCIDENTS) if args.case=="all" else [args.case]
    rows=[]
    for scenario in names:
        result=start_triage(graph,INCIDENTS[scenario],scenario)
        if result.get("__interrupt__") and args.approval!="pause":
            result=resume_triage(graph,scenario,args.approval=="approve")
        rows.append(summarize(result))
        if args.replay and not result.get("__interrupt__"):
            replay=start_triage(graph,INCIDENTS[scenario],scenario+"-replay")
            if replay.get("__interrupt__") and args.approval!="pause":
                replay=resume_triage(graph,scenario+"-replay",args.approval=="approve")
            rows.append({"replay":True,**summarize(replay)})
    print(json.dumps({"results":rows,"unique_recommendation_records":len(ledger.records),
                      "side_effects":"none; in-memory recommendation log only"},indent=2))

if __name__=="__main__":
    main()
