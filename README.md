# ApexMotion Supplier Risk Agent

A classroom demo using LangChain `create_agent`, ChatOpenAI against EURI, LangSmith tracing, Python `@tool` functions, memory/checkpointing, guardrails and human approval.

## Setup — Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Set private `EURI_API_KEY`, `EURI_MODEL`, `LANGSMITH_API_KEY`, and `LANGSMITH_PROJECT`. Use a model ID enabled for your EURI account. Never paste keys into chat, notebooks, source code or Git. `.env` is ignored by Git.

## Run

```powershell
python -m apexmotion_agent.agent
```

Choose:
1. Tool calls: supplier, inventory, deterministic cover, affected plants.
2. Statelessness: no checkpointer; second turn should not reliably know the earlier part.
3. Short-term memory: `InMemorySaver`, two thread IDs, inspect `agent.get_state`.
4. SQLite memory: writes `agent_memory.db`. Stop the process/restart kernel, then:
   ```powershell
   python -m apexmotion_agent.agent_resume
   ```
5. Guardrails: one injection phrase blocked with a fixed response and one normal request allowed.
6. Human approval: the purchase-order draft tool is interrupted before execution. Type `APPROVE` or reject.

## LangSmith trace

Enable in `.env`:
```dotenv
LANGCHAIN_TRACING_V2=true
LANGSMITH_API_KEY=your_private_key
LANGSMITH_PROJECT=apexmotion-supplier-risk-agent
```
Then run:
```powershell
python -m apexmotion_agent.trace_demo
```
Open the named LangSmith project and inspect the agent run, model/tool child spans, token usage if returned by EURI, and latency. Do not invent token counts if the provider response omits usage metadata. Traces can contain prompts and tool data; use mock data only.

## Mock case data and calculation

- MCU-X91 on hand: 142,000
- Daily use: 18,500
- Incoming shipment: 80,000 in 9 days
- Days of cover is computed by Python: 142,000 / 18,500 = 7.68 days (about 7.7).
- 9-day demand = 18,500 × 9 = 166,500; indicative pre-arrival gap = 166,500 − 142,000 = 24,500.
- Potentially affected plants named in this assignment: Bengaluru, Pune, Munich.

The mock dataset has no supplier contact information. The output middleware additionally redacts email and phone-like strings. Prompt-injection phrase matching is a classroom demonstration, not a complete security boundary.

## MCP extra credit

The optional MCP server/client integration is not included because the 5 December MCP practical and 6 December Hospital MCP source files were not available to inspect. The core assignment does not require MCP. Once those class instructions are supplied, expose `get_supplier` and `get_part_inventory` as read-only MCP tools using the exact class transport/client pattern.

## Notes

- `InMemorySaver` is process-local and for testing.
- `SqliteSaver` is a lightweight local demo, not a multi-user production persistence layer.
- SQLite checkpoints preserve conversation state per `thread_id`; they are not a general cross-thread long-term profile store.
- The EURI model name is deliberately a placeholder: confirm the enabled model ID in your EURI account.
- Human approval is implemented with LangChain `HumanInTheLoopMiddleware`; checkpointer is required for pause/resume.
- This demo never connects to ERP and never places a real purchase order.
