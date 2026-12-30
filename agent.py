from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
from tools import ALL_TOOLS

SYSTEM_PROMPT = (
    "You are a capable task-execution agent. Inspect available files or databases "
    "using your tools before answering, and summarize results clearly."
)

def build_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0,
    )
    checkpointer = InMemorySaver()
    return create_agent(
        model=llm,
        tools=ALL_TOOLS,
        checkpointer=checkpointer,
        system_prompt=SYSTEM_PROMPT,
    )
