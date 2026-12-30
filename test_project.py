import unittest
from unittest.mock import patch
from langgraph.types import Command
import project as p

class TestIncidentWorkflow(unittest.TestCase):
    def setUp(self):
        self.graph,self.ledger=p.build_workflow()
        self.calls=[]
        def blocked(*a,**kw):
            self.calls.append("attempt")
            raise AssertionError("Unexpected outbound network attempt")
        self.patches=[patch("socket.create_connection",side_effect=blocked),
                      patch("socket.socket.connect",side_effect=blocked)]
        for x in self.patches:x.start()
    def tearDown(self):
        for x in reversed(self.patches):x.stop()
        self.assertEqual(self.calls,[])
    def test_routine_parallel_fan_in(self):
        r=p.start_triage(self.graph,p.INCIDENTS["queue-backlog"],"a")
        self.assertEqual(r["risk"],"routine")
        self.assertEqual(r["outcome"],"recommendation_recorded")
        self.assertEqual({e["source"] for e in r["evidence"]},{"telemetry","change_log"})
        self.assertEqual(len(self.ledger.records),1)
        self.assertEqual(self.graph.get_state(p.configuration("a")).next,())
    def test_high_risk_checkpoint_interrupt_and_approval(self):
        r=p.start_triage(self.graph,p.INCIDENTS["deployment-regression"],"b")
        self.assertTrue(r["__interrupt__"])
        self.assertEqual(len(self.ledger.records),0)
        self.assertIn("approval",self.graph.get_state(p.configuration("b")).next)
        approved=p.resume_triage(self.graph,"b",True)
        self.assertEqual(approved["decision"],"approved")
        self.assertEqual(approved["risk"],"high")
        self.assertEqual(len(self.ledger.records),1)
    def test_decline_does_not_record(self):
        p.start_triage(self.graph,p.INCIDENTS["deployment-regression"],"c")
        r=p.resume_triage(self.graph,"c",False)
        self.assertEqual((r["outcome"],r["record_id"]),("declined",""))
        self.assertFalse(self.ledger.records)
    def test_missing_evidence_defers_even_above_threshold(self):
        r=p.start_triage(self.graph,p.INCIDENTS["missing-signals"],"d")
        self.assertEqual((r["risk"],r["outcome"]),("unknown","needs_evidence"))
        self.assertFalse(self.ledger.records)
    def test_idempotent_repeat_and_distinct_threads(self):
        a=p.start_triage(self.graph,p.INCIDENTS["queue-backlog"],"one")
        b=p.start_triage(self.graph,p.INCIDENTS["queue-backlog"],"two")
        self.assertEqual(a["record_id"],b["record_id"])
        self.assertEqual(len(self.ledger.records),1)
        self.assertNotEqual(self.graph.get_state(p.configuration("one")).config,
                            self.graph.get_state(p.configuration("two")).config)
    def test_replay_saved_pre_record_checkpoint(self):
        r=p.start_triage(self.graph,p.INCIDENTS["queue-backlog"],"replay")
        snapshot=next(s for s in self.graph.get_state_history(p.configuration("replay")) if s.next==("record",))
        replay=self.graph.invoke(None,snapshot.config)
        self.assertEqual(replay["record_id"],r["record_id"])
        self.assertEqual(len(self.ledger.records),1)
    def test_changed_evidence_creates_distinct_record(self):
        a=p.start_triage(self.graph,p.INCIDENTS["queue-backlog"],"x")
        changed={**p.INCIDENTS["queue-backlog"],"queue_depth":300}
        b=p.start_triage(self.graph,changed,"y")
        self.assertNotEqual(a["record_id"],b["record_id"])
        self.assertEqual(len(self.ledger.records),2)
    def test_reject_invalid_input(self):
        with self.assertRaises(ValueError):p.start_triage(self.graph,{**p.INCIDENTS["queue-backlog"],"error_rate":2},"bad")
        with self.assertRaises(ValueError):p.resume_triage(self.graph,"bad","yes")
if __name__=="__main__":unittest.main(verbosity=2)
