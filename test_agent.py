from agent.core import run_agent


if __name__ == "__main__":
    question = "What are the cancellation requirements?"

    answer = run_agent(
        question=question,
        file_path="samples/empty_contract.txt"
    )

    print("\nBEYONDTERMS ANSWER:")
    print(answer)