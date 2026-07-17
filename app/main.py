from app.llm.rag import ask_rag


def main():
    while True:
        question = input("\nAsk a question (or type exit): ")

        if question.lower() == "exit":
            print("\nGoodbye!")
            break

        answer, sources = ask_rag(question)

        print("\nAnswer:\n")
        print(answer)

        print("\nSources:")

        for source in sources:
            print(f"- {source}")


if __name__ == "__main__":
    main()