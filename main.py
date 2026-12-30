from dotenv import load_dotenv
from agent import build_agent

load_dotenv()

def main():
    agent = build_agent()
    print("Gemini Agent (v2 with JSON, SQLite & Memory) ready. Type 'exit' to quit.\n")
    config = {"configurable": {"thread_id": "session-1"}}

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        if not user_input:
            continue

        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config=config,
        )
        print(f"\nAgent: {result['messages'][-1].text}\n")

if __name__ == "__main__":
    main()
