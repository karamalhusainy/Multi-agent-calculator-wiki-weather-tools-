from agent.agent_builder import build_agent

def main():
    print("Type 'exit' to quit.\n")

    agent_executor = build_agent()

    while True:
        user_input = input("Ask something: ")

        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        response = agent_executor.invoke({"input": user_input})
        print("\nAnswer:")
        print(response["output"])
        print("-" * 50)


if __name__ == "__main__":
    main()