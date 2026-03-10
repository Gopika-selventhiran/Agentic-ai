from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from vector_store import load_database


def create_chain():

    db = load_database()

    retriever = db.as_retriever()

    llm = ChatOpenAI(
        temperature=0
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )

    return qa_chain


def ask_pdf(chain, question):

    response = chain({"query": question})

    answer = response["result"]

    return answer