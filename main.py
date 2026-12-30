from dotenv import load_dotenv
from agent import build_agent

load_dotenv()

def print_turn_trace(messages: list, start_index: int) -> None:
    """Prints every step the agent took during the current turn."""
    print("\n--- Agent Execution Trace ---")
    for step, msg in enumerate(messages[start_index:], start=1):
        msg_type = msg.type.upper()

        # 1. User input
        if msg_type == "HUMAN":
            print(f"[{step}] HUMAN: {msg.content}")

        # 2. LLM decision (either calling a tool or giving a final answer)
        elif msg_type == "AI":
            if getattr(msg, "tool_calls", None):
                for call in msg.tool_calls:
                    print(f"[{step}] AI -> TOOL CALL: {call['name']}({call['args']})")
            else:
                print(f"[{step}] AI -> FINAL ANSWER")

        # 3. Python tool execution result
        elif msg_type == "TOOL":
            preview = str(msg.content)[:120].replace("\n", " ")
            print(f"[{step}] TOOL ({msg.name}) -> {preview}")

    print("-----------------------------\n")

def main():
    agent = build_agent()
    print("Gemini Agent (Trace Mode) ready. Type 'exit' to quit.\n")
    config = {"configurable": {"thread_id": "session-1"}}

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        if not user_input:
            continue

        # Check how many messages existed in memory before this turn
        existing_state = agent.get_state(config)
        prev_count = len(existing_state.values.get("messages", []))

        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config=config,
        )

        # Print the step-by-step trace for this turn only
        print_turn_trace(result["messages"], prev_count)
        print(f"Agent: {result['messages'][-1].text}\n")

if __name__ == "__main__":
    main()
