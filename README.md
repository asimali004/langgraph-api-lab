<div align="center">

# LangGraph API Lab

**Stateful workflows · checkpoints · human approval**

[Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/langgraph-from-basics-to-durable-agents) · [Open notebook](./langgraph-from-basics-to-durable-agents.ipynb) · [Practical project](#practical-project) · [All 13 workshops](https://github.com/asimali004/ai-engineering-api-notebooks)

[![LangGraph API tree — click to explore](api-tree-preview.svg)](https://asimali004.github.io/ai-engineering-api-notebooks/langgraph.html)

**[Launch the interactive API map](https://asimali004.github.io/ai-engineering-api-notebooks/langgraph.html)** — expand branches, search sections and inspect the learning tree.

</div>

## What is inside?

| Resource | Description |
| --- | --- |
| [Notebook](./langgraph-from-basics-to-durable-agents.ipynb) | Original version-pinned workshop — clean, runnable source |
| [Live API tree](https://asimali004.github.io/ai-engineering-api-notebooks/langgraph.html) | Independently hosted search, branch expansion and node inspection |
| [Offline API tree](./api-tree.html) | Self-contained HTML; download and open in a browser (GitHub renders it as source) |
| [Project](./project.py) | Incident Triage & Recommendation Ledger, executable local CLI |
| [Tests](./test_project.py) | Deterministic behavioral assertions and no-network checks |
| [Requirements](./requirements.txt) | Exact main-framework dependencies |

**Pinned main package:** `langgraph==1.3.6`. Local graph/runtime examples; optional external stores and model providers remain separately scoped. State graphs, durable runtime, stores and persistence; local API execution plus explicit backend gates.

## Expandable API tree

This is the same curated tree hierarchy as the interactive notebook navigator: **189 API/group nodes beneath the root**. Click a group to expand it, then follow the notebook section reference. Collapsible branches use native GitHub Markdown HTML; no JavaScript is needed to browse this README. These labels describe the workshop curriculum, not an exhaustive claim of executed public APIs.

<ul>
<li><details><summary><strong>LangGraph</strong> <small>(189 descendants)</small></summary><ul>
<li><details><summary><strong>Graph foundations</strong> <small>(8 descendants)</small></summary><ul>
<li><strong>First StateGraph</strong> <small>[Section 1 · Notebook example]</small> — Nodes return partial state updates, not a replacement of every field. START and END are sentinel values; a graph is compiled before invocation.</li>
<li><strong>Entry and finish conveniences</strong> <small>[Section 2 · Notebook example]</small> — These convenience methods configure the same sentinel connections. Node names are meaningful for tracing.</li>
<li><strong>State reducers</strong> <small>[Section 3 · Notebook example]</small> — A reducer defines how multiple updates combine. Without one, simultaneous writes to a single-value state key are ambiguous. Keep reducers associative for parallel fan-in.</li>
<li><strong>Conditional edges and path map</strong> <small>[Section 4 · Notebook example]</small> — A routing function returns a label. Map the labels to nodes and verify both branches, not just the happy path.</li>
<li><strong>Command combines state mutation with routing</strong> <small>[Section 5 · Notebook example]</small> — A node can issue an update and a destination together. Use an annotated return type to document the possible destinations.</li>
<li><strong>Dynamic map/reduce using Send</strong> <small>[Section 6 · Notebook example]</small> — Static fan-out is appropriate for fixed workers. Send distributes one input-dependent job per item and allows each worker to receive its own smaller state.</li>
<li><strong>Input, output and private state schemas</strong> <small>[Section 7 · Notebook example]</small> — Limit your public interface. The internal schema can include scratch fields that the input or output contracts do not expose.</li>
<li><strong>Typed per-run runtime context</strong> <small>[Section 8 · Notebook example]</small> — State is data produced by graph steps; runtime context is an invocation-specific dependency. Keep credentials out of serializable state.</li>
</ul></details></li>
<li><details><summary><strong>Runtime, streaming and async</strong> <small>(6 descendants)</small></summary><ul>
<li><strong>RunnableConfig and invoking multiple requests</strong> <small>[Section 9 · Notebook example]</small> — Config passes runtime options independently from state. batch accepts separate inputs and returns results aligned to input order.</li>
<li><strong>Streaming updates vs values</strong> <small>[Section 10 · Notebook example]</small> — Updates expose node-keyed changes; values expose state snapshots. Neither is model-token streaming. A stream can be consumed incrementally.</li>
<li><details><summary><strong>Custom streaming events</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>get_stream_writer</strong> <small>[Section 11 · Notebook example]</small> — langgraph.config.get_stream_writer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Asynchronous execution and streaming</strong> <small>[Section 12 · Fixture]</small> — An async node can await I/O. This example uses asyncio.sleep only as a harmless local scheduling fixture, not a throughput benchmark.</li>
</ul></details></li>
<li><details><summary><strong>Messages, tools and checkpoints</strong> <small>(11 descendants)</small></summary><ul>
<li><strong>Message-aware state and IDs</strong> <small>[Section 13 · Notebook example]</small> — add_messages merges message histories. A newer message with the same ID replaces the prior message; this differs from generic list concatenation.</li>
<li><details><summary><strong>ToolNode and tools_condition</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>ToolNode</strong> <small>[Section 14 · Notebook example]</small> — langgraph.prebuilt.ToolNode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>tools_condition</strong> <small>[Section 14 · Notebook example]</small> — langgraph.prebuilt.tools_condition appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Real graph, scripted tool-calling loop</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>ToolNode</strong> <small>[Section 15 · Fixture]</small> — langgraph.prebuilt.ToolNode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Checkpointed conversation threads</strong> <small>[Section 16 · Notebook example]</small> — Checkpointing keeps snapshots per thread. An in-memory saver is for notebooks and tests, not durable multi-process production storage.</li>
<li><strong>Snapshot history and update_state</strong> <small>[Section 17 · Notebook example]</small> — A checkpoint includes metadata, configuration and a task list. Use history for investigation. A manual state update creates a new checkpoint; it is not a destructive rewrite of old history.</li>
<li><strong>Async state access</strong> <small>[Section 18 · Notebook example]</small> — The same state store can be queried from async callers. Never use concurrently shared thread IDs for unrelated users.</li>
</ul></details></li>
<li><details><summary><strong>Interrupts and durable workflows</strong> <small>(6 descendants)</small></summary><ul>
<li><strong>Dynamic interrupt and authorized resume</strong> <small>[Section 19 · Notebook example]</small> — interrupt suspends a node and exposes a review payload. Resume with a Command using the same checkpointed thread. Code before interrupt may run again, so do not perform irreversible side effects before approval.</li>
<li><strong>Static breakpoints</strong> <small>[Section 20 · Notebook example]</small> — Static interrupt_before and interrupt_after are useful debugging controls. Unlike dynamic interrupts, resume passes None rather than a human answer.</li>
<li><strong>Subgraph composition</strong> <small>[Section 21 · Notebook example]</small> — A compiled graph can itself be a node when its state contract is compatible. Keep subgraph boundaries explicit and understand checkpointer inheritance before adding durable persistence.</li>
<li><strong>RetryPolicy and transient failures</strong> <small>[Section 22 · Notebook example]</small> — Retry only anticipated failures. This intentionally failing local node succeeds on the second invocation. Use bounded attempts and explicit transient exception classes.</li>
<li><strong>Guard against infinite loops</strong> <small>[Section 23 · Notebook example]</small> — A recursion limit bounds graph supersteps, not Python recursion. Test that an incorrectly routed loop raises a controlled error.</li>
<li><strong>Parallel branch conflict detection</strong> <small>[Section 24 · Notebook example]</small> — A graph should reject ambiguous concurrent writes instead of silently losing one. Define a reducer if you intend to merge updates.</li>
</ul></details></li>
<li><details><summary><strong>Stores, cache and functional API</strong> <small>(22 descendants)</small></summary><ul>
<li><details><summary><strong>InMemoryStore direct CRUD</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>InMemoryStore</strong> <small>[Section 25 · Notebook example]</small> — langgraph.store.memory.InMemoryStore appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>put</strong> <small>[Section 25 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.put appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>get</strong> <small>[Section 25 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.get appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>search</strong> <small>[Section 25 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.search appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>delete</strong> <small>[Section 25 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Store injected in runtime</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>InMemoryStore</strong> <small>[Section 26 · Notebook example]</small> — langgraph.store.memory.InMemoryStore appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>put</strong> <small>[Section 26 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.put appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>CachePolicy</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>CachePolicy</strong> <small>[Section 27 · Notebook example]</small> — langgraph.types.CachePolicy appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>InMemoryCache</strong> <small>[Section 27 · Notebook example]</small> — langgraph.cache.memory.InMemoryCache appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Functional API entrypoint and task</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>entrypoint</strong> <small>[Section 28 · Notebook example]</small> — langgraph.func.entrypoint appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Functional API: interrupt and previous result</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>entrypoint</strong> <small>[Section 29 · Notebook example]</small> — langgraph.func.entrypoint appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Capstone: testable service desk graph</strong> <small>[Section 30 · Notebook example]</small> — Combine routing, dynamic tasks, checkpoints and human review. This fictional service desk proposes a repair cost but never takes payment or contacts anyone. Cases run independently and assert each route.</li>
</ul></details></li>
<li><details><summary><strong>Graph configuration and schema</strong> <small>(10 descendants)</small></summary><ul>
<li><strong>add_sequence, validate and named nodes</strong> <small>[Section 31 · Notebook example]</small> — The builder supports a linear sequence shorthand. Validate the topology explicitly before compilation when constructing it programmatically.</li>
<li><strong>Conditional entry point</strong> <small>[Section 32 · Notebook example]</small> — Choose an initial node based on the public input. This avoids a no-op dispatch node.</li>
<li><strong>Node defaults</strong> <small>[Section 33 · Notebook example]</small> — Use default policies for repeated node behavior and override them per node where necessary. This test counts attempts for a transient failure.</li>
<li><details><summary><strong>Overwrite reducer state</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>Overwrite</strong> <small>[Section 34 · Notebook example]</small> — langgraph.types.Overwrite appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>RemoveMessage and explicit history pruning</strong> <small>[Section 35 · Notebook example]</small> — Deleting a specific message via ID is a state mutation. Do not prune conversation history accidentally when a checkpointer is retaining older snapshots.</li>
<li><strong>Schema inspection</strong> <small>[Section 36 · Notebook example]</small> — A graph declares input and output models. Serialization contracts come from those models; call this upfront for automated API documentation.</li>
<li><strong>Discover compiled subgraphs</strong> <small>[Section 37 · Notebook example]</small> — Subgraphs have namespaces. This is useful when reviewing an orchestration tree. Recursion must be understood before tracing nested state.</li>
<li><strong>Cache clearing</strong> <small>[Section 38 · Notebook example]</small> — Clear node caches when stale algorithm outputs are no longer valid. Here the same exact input is computed again after a cache clear.</li>
</ul></details></li>
<li><details><summary><strong>Persistence, policies and state</strong> <small>(26 descendants)</small></summary><ul>
<li><strong>Direct checkpoint API</strong> <small>[Section 39 · Notebook example]</small> — A saver can retrieve raw checkpoints and metadata. A graph&#x27;s application-facing snapshots are usually easier to use, but saver-level inspection helps on failure.</li>
<li><strong>Delete isolated test checkpoint threads and probe copy support</strong> <small>[Section 40 · Notebook example]</small> — The base saver exposes thread copying, but the pinned in-memory backend does not implement it. Demonstrate this limitation and delete only a freshly created fictional thread.</li>
<li><details><summary><strong>Store batch operation objects</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>InMemoryStore</strong> <small>[Section 41 · Notebook example]</small> — langgraph.store.memory.InMemoryStore appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>batch</strong> <small>[Section 41 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.batch appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>PutOp</strong> <small>[Section 41 · Notebook example]</small> — langgraph.store.base.PutOp appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>GetOp</strong> <small>[Section 41 · Notebook example]</small> — langgraph.store.base.GetOp appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>SearchOp</strong> <small>[Section 41 · Notebook example]</small> — langgraph.store.base.SearchOp appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Async store CRUD</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>InMemoryStore</strong> <small>[Section 42 · Notebook example]</small> — langgraph.store.memory.InMemoryStore appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>aput</strong> <small>[Section 42 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.aput appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>abatch</strong> <small>[Section 42 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.abatch appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>adelete</strong> <small>[Section 42 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.adelete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>alist_namespaces</strong> <small>[Section 42 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.alist_namespaces appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Functional entrypoint.final and prior saved value</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>final</strong> <small>[Section 43 · Notebook example]</small> — langgraph.func.entrypoint.final appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Bulk state updates</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>StateUpdate</strong> <small>[Section 44 · Notebook example]</small> — langgraph.types.StateUpdate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>TimeoutPolicy construction</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>TimeoutPolicy</strong> <small>[Section 45 · Notebook example]</small> — langgraph.types.TimeoutPolicy appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>run_timeout</strong> <small>[Section 45 · Notebook example]</small> — langgraph.types.TimeoutPolicy.run_timeout appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Runnable composition and events</strong> <small>(8 descendants)</small></summary><ul>
<li><strong>Graph runnable type and configuration members</strong> <small>[Section 46 · Notebook example]</small> — Compiled graphs implement the Runnable interface. Inspect configuration, channel definitions and injected services from the actual compiled objects. Default None values are real observations, not omitted parameters.</li>
<li><strong>Runnable composition methods</strong> <small>[Section 47 · Notebook example]</small> — A compiled graph is a Runnable, so pipe, pick, assign and map compose it with other deterministic processing instead of introducing a second orchestration framework.</li>
<li><strong>Batch as completed</strong> <small>[Section 48 · Notebook example]</small> — Completion order is not input order. Returned index values preserve identity, so re-sort if your downstream consumer expects ordered rows.</li>
<li><strong>Local graph as a typed tool</strong> <small>[Section 49 · Notebook example]</small> — as_tool wraps a graph using a schema and meaningful description. Only local fee calculation is exposed.</li>
<li><strong>Transform and asynchronous transform</strong> <small>[Section 50 · Notebook example]</small> — Runnable transform receives a stream of input values. In a graph, iteration handles chunks according to Runnable aggregation semantics; here supply a single complete dictionary.</li>
<li><strong>Structured runtime events and logs</strong> <small>[Section 51 · Notebook example]</small> — The event interface exposes local execution events and the log interface yields trace deltas. Neither calls LangSmith in this notebook.</li>
<li><strong>Runnable listeners</strong> <small>[Section 52 · Notebook example]</small> — Listeners record lifecycle events locally. These callbacks must be idempotent; they should never trigger unapproved external communications.</li>
<li><strong>Runnable retry and fallback wrappers</strong> <small>[Section 53 · Notebook example]</small> — These wrappers act at the runnable boundary, distinct from node-specific retry policies. Use a narrow error trigger, bounded attempts, and an explicit fallback result.</li>
</ul></details></li>
<li><details><summary><strong>Nested graphs and backend contracts</strong> <small>(24 descendants)</small></summary><ul>
<li><strong>Parent Command in a nested graph</strong> <small>[Section 54 · Notebook example]</small> — A child node can route to a parent destination by using Command.PARENT. State updates must be shared safely between the two graph schemas.</li>
<li><details><summary><strong>Policy attributes and typed results</strong> <small>(5 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(4 descendants)</small></summary><ul>
<li><strong>GraphOutput</strong> <small>[Section 55 · Notebook example]</small> — langgraph.types.GraphOutput appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>Interrupt</strong> <small>[Section 55 · Notebook example]</small> — langgraph.types.Interrupt appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>value</strong> <small>[Section 55 · Notebook example]</small> — langgraph.types.GraphOutput.value appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>interrupts</strong> <small>[Section 55 · Notebook example]</small> — langgraph.types.GraphOutput.interrupts appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Saver-level raw persistence and pending writes</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>empty_checkpoint</strong> <small>[Section 56 · Notebook example]</small> — langgraph.checkpoint.base.empty_checkpoint appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>create_checkpoint</strong> <small>[Section 56 · Notebook example]</small> — langgraph.checkpoint.base.create_checkpoint appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Serializer round trip and allowlist</strong> <small>(4 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(3 descendants)</small></summary><ul>
<li><strong>JsonPlusSerializer</strong> <small>[Section 57 · Notebook example]</small> — langgraph.checkpoint.serde.jsonplus.JsonPlusSerializer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>dumps_typed</strong> <small>[Section 57 · Notebook example]</small> — langgraph.checkpoint.serde.jsonplus.JsonPlusSerializer.dumps_typed appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>loads_typed</strong> <small>[Section 57 · Notebook example]</small> — langgraph.checkpoint.serde.jsonplus.JsonPlusSerializer.loads_typed appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Backend support probes</strong> <small>[Section 58 · Notebook example]</small> — Not every BaseCheckpointSaver method has an implementation in InMemorySaver. Probe each in a disposable saver and record the actual response or exception. This is a capability demonstration rather than a successful operation claim.</li>
<li><details><summary><strong>Store feature flags</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>InMemoryStore</strong> <small>[Section 59 · Notebook example]</small> — langgraph.store.memory.InMemoryStore appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>supports_ttl</strong> <small>[Section 59 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.supports_ttl appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>index_config</strong> <small>[Section 59 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.index_config appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>ttl_config</strong> <small>[Section 59 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.ttl_config appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>embeddings</strong> <small>[Section 59 · Notebook example]</small> — langgraph.store.memory.InMemoryStore.embeddings appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Pregel, channels and runtime</strong> <small>(53 descendants)</small></summary><ul>
<li><details><summary><strong>Low-level Pregel and NodeBuilder</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>Pregel</strong> <small>[Section 60 · Notebook example]</small> — langgraph.pregel.Pregel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>build</strong> <small>[Section 60 · Notebook example]</small> — langgraph.prebuilt.ToolNode.build appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>invoke</strong> <small>[Section 60 · Notebook example]</small> — langgraph.pregel.Pregel.invoke appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>LastValue</strong> <small>[Section 60 · Notebook example]</small> — langgraph.channels.LastValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>get_graph</strong> <small>[Section 60 · Notebook example]</small> — langgraph.pregel.Pregel.get_graph appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Read-only channel dependencies and topics</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>Pregel</strong> <small>[Section 61 · Notebook example]</small> — langgraph.pregel.Pregel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>Topic</strong> <small>[Section 61 · Notebook example]</small> — langgraph.channels.Topic appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>update</strong> <small>[Section 61 · Notebook example]</small> — langgraph.channels.Topic.update appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>invoke</strong> <small>[Section 61 · Notebook example]</small> — langgraph.pregel.Pregel.invoke appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>LastValue</strong> <small>[Section 61 · Notebook example]</small> — langgraph.channels.LastValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>NodeBuilder policies</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>CachePolicy</strong> <small>[Section 62 · Notebook example]</small> — langgraph.types.CachePolicy appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>NodeBuilder</strong> <small>[Section 62 · Notebook example]</small> — langgraph.pregel.NodeBuilder appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Channel lifecycle and snapshots</strong> <small>(5 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(4 descendants)</small></summary><ul>
<li><strong>LastValue</strong> <small>[Section 63 · Notebook example]</small> — langgraph.channels.LastValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>Topic</strong> <small>[Section 63 · Notebook example]</small> — langgraph.channels.Topic appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>BinaryOperatorAggregate</strong> <small>[Section 63 · Notebook example]</small> — langgraph.channels.BinaryOperatorAggregate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>EphemeralValue</strong> <small>[Section 63 · Notebook example]</small> — langgraph.channels.EphemeralValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Stream result schema and snapshots</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>id</strong> <small>[Section 64 · Notebook example]</small> — langgraph.channels.Topic.id appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>name</strong> <small>[Section 64 · Notebook example]</small> — langgraph.channels.Topic.name appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>path</strong> <small>[Section 64 · Notebook example]</small> — langgraph.channels.Topic.path appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>error</strong> <small>[Section 64 · Notebook example]</small> — langgraph.channels.Topic.error appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>interrupts</strong> <small>[Section 64 · Notebook example]</small> — langgraph.channels.Topic.interrupts appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Stream modes with typed records</strong> <small>[Section 65 · Notebook example]</small> — The modern v2 protocol returns labeled stream parts. Run a persisted graph with values, updates, checkpoint, task and debug subscriptions, then inspect the actual structure instead of guessing event keys.</li>
<li><details><summary><strong>Runtime helpers and metadata</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>ExecutionInfo</strong> <small>[Section 66 · Fixture]</small> — langgraph.runtime.ExecutionInfo appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>Runtime</strong> <small>[Section 66 · Fixture]</small> — langgraph.runtime.Runtime appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>merge</strong> <small>[Section 66 · Fixture]</small> — langgraph.runtime.Runtime.merge appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>RunControl</strong> <small>[Section 66 · Fixture]</small> — langgraph.runtime.RunControl appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>request_drain</strong> <small>[Section 66 · Fixture]</small> — langgraph.runtime.RunControl.request_drain appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Additional channel semantics</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>AnyValue</strong> <small>[Section 67 · Notebook example]</small> — langgraph.channels.AnyValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>update</strong> <small>[Section 67 · Notebook example]</small> — langgraph.channels.AnyValue.update appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>UntrackedValue</strong> <small>[Section 67 · Notebook example]</small> — langgraph.channels.UntrackedValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>langgraph.channels.UntrackedValue.update</strong> <small>[Section 67 · Notebook example]</small> — langgraph.channels.UntrackedValue.update appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>NamedBarrierValue</strong> <small>[Section 67 · Notebook example]</small> — langgraph.channels.NamedBarrierValue appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Trace policy and payload omission</strong> <small>(5 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(4 descendants)</small></summary><ul>
<li><strong>TracePolicy</strong> <small>[Section 68 · Notebook example]</small> — langgraph.types.TracePolicy appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>process_outputs</strong> <small>[Section 68 · Notebook example]</small> — langgraph.types.TracePolicy.process_outputs appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>process_inputs</strong> <small>[Section 68 · Notebook example]</small> — langgraph.types.TracePolicy.process_inputs appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>ensure_valid_checkpointer</strong> <small>[Section 68 · Notebook example]</small> — langgraph.types.ensure_valid_checkpointer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Explicit runtime capability boundaries</strong> <small>[Section 69 · Notebook example]</small> — The final five formerly signature-only methods are not normal high-level application APIs. The attach_* methods are graph compiler hooks requiring internal node/branch specs and are exercised indirectly by compile; calling them on an already-built graph…</li>
</ul></details></li>
<li><details><summary><strong>Reference, production and exercises</strong> <small>(4 descendants)</small></summary><ul>
<li><strong>Public module export inventory</strong> <small>[Section 70 · Reference]</small> — Use the pinned modules’ own __all__ lists rather than a fabricated count. Type aliases describe contracts, not functions to call. Data record classes describe runtime events: annotate and inspect fields, rather than manufacture success. The ledger…</li>
<li><strong>Production boundary</strong> <small>[Section 71 · Gated]</small> — Notebook section covering Production boundary. Requires explicitly configured compatible resources.</li>
<li><strong>API coverage ledger</strong> <small>[Section 72 · Gated]</small> — This ledger records which named API elements have executing examples above. Additional exported members are inspected, not falsely claimed tested. Optional backends and online services are deliberately gated.</li>
<li><strong>Exercises</strong> <small>[Section 73 · Notebook example]</small> — The practical lesson: build a graph whose state and transitions you can reason about independently of model behavior.</li>
</ul></details></li>
</ul></details></li>
</ul>


## Practical project

### Incident Triage & Recommendation Ledger

Service incidents are easy to route incorrectly when telemetry is incomplete or a recent deploy changes the likely diagnosis. This miniature operations workflow joins two simulated evidence sources, routes according to risk, and waits for a human before recording a high-risk recommendation.

```mermaid
flowchart TD
  A[Validated synthetic incident] --> B[Telemetry]
  A --> C[Change log]
  B --> D[Assess evidence]
  C --> D
  D -->|Routine| E[Record recommendation]
  D -->|High risk| F[Human approval interrupt]
  D -->|Missing evidence| G[Defer]
  F -->|Approve| E
  F -->|Decline| H[No record]
  E --> I[Idempotent in-memory ledger]
```

### Run locally

Use Python 3.12 in a new virtual environment. Package setup may require Internet access to a public package registry; project execution itself uses fictional local data. No account, provider keys, GPU or paid service is needed.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py --case all --approval approve --replay
python project.py --case deployment-regression --approval pause
python project.py --case deployment-regression --approval decline
python -m unittest -v
```

Windows activation: `.venv\Scripts\activate`.

### Verified results

| Fixture | Risk | Decision | Result |
| --- | --- | --- | --- |
| Queue backlog | routine | not required | recommend inspection |
| Deployment regression | high | approved in demo | record recommendation, no operation |
| Missing signals | unknown | deferred | request evidence before recommending any change |

Verified run: **8/8 unittest tests passed**. A separate CLI run with socket guards installed before imports recorded zero connection attempts. When the CLI repeated all three incidents in distinct threads, the ledger retained **two unique recommendations**, with the identical record IDs on repeat. The separate checkpoint test replayed an actual saved pre-record graph checkpoint and still contained one ledger entry.

### Design and limitations

- Actual `StateGraph` nodes, `START` / `END`, reducer-based parallel evidence fan-in, conditional edges, `interrupt()`, `Command(resume=...)`, and `InMemorySaver`.
- Human review is required before the high-risk recommendation can be recorded. The CLI's `--approval approve` is an explicit simulated decision, not automatic approval in a real system.
- Independent checkpoint history and thread IDs demonstrate replay in the current process. The idempotency key hashes canonical evidence and recommendation; a changed evidence record yields a distinct key.
- **Scope:** checkpoints and ledger are process-local. Persistence across restarts requires a supported persistent backend plus a transactional durable ledger. No production incident data, network calls, monitoring integrations, deployment instructions or actual infrastructure changes are used.

## Study the API

The [Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/langgraph-from-basics-to-durable-agents) contains successful CPU-run outputs. The [GitHub notebook](./langgraph-from-basics-to-durable-agents.ipynb) is the exact clean source, cross-linked to the other twelve notebook titles. Read the searchable API inventory and distinguish direct execution, local fixtures, inspected attributes, and external features that are gated.

Main collection: [AI Engineering API Notebooks](https://github.com/asimali004/ai-engineering-api-notebooks) · [All interactive maps](https://asimali004.github.io/ai-engineering-api-notebooks/).

## Sources and responsible reuse

Official versioned API references are cited in the notebook's inventory. Projects use original fictional scenarios. The relevant library licenses and upstream terms continue to apply; this repository does not declare a new repository-wide license.

