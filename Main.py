from vector_store import create_database
from rag_chain import create_chain, ask_pdf
from interface import welcome, display_answer

def main():

    print("Loading PDF documents...")

    create_database()

    chain = create_chain()

    welcome()

    while True:

        question = input("Ask Question: ")

        if question.lower() == "exit":
            print("Exiting AI Agent...")
            break

        answer = ask_pdf(chain, question)

        display_answer(answer)


if __name__ == "__main__":
    main()