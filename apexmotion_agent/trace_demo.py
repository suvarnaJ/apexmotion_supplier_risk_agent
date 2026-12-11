from .agent import make_agent, ask
if __name__=="__main__":
    agent=make_agent()
    print(ask(agent,"Calculate days of cover for MCU-X91 and list the affected plants.","trace-demo"))
    print("Open the LANGSMITH_PROJECT in LangSmith and inspect model/tool spans, token usage if supplied by EURI, and latency.")
