import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver
from .agent import make_agent, cfg

if __name__ == "__main__":
    conn = sqlite3.connect("agent_memory.db", check_same_thread=False)
    agent = make_agent(SqliteSaver(conn))
    print("Restored state:", agent.get_state(cfg("persistent-user")))
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Which part did I ask you to remember?"}]},
        cfg("persistent-user"),
    )
    print("Follow-up:", result["messages"][-1].content)
    conn.close()
