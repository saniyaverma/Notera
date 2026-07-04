from langchain_ollama import ChatOllama


MODEL_NAME = "llama3.2:3b"


def get_llm():

    llm = ChatOllama(
        model=MODEL_NAME,
        temperature=0
    )

    return llm


def generate_answer(llm, retrieved_docs, question):

    context = "\n\n".join(
    doc.page_content for doc in retrieved_docs
    )
    print("=" * 80)
    print("CONTEXT SENT TO LLM:")
    print(context)
    print("=" * 80)

    prompt = f"""
     You are Notera,
     an AI Course Companion.

     Rules:

     1. Answer ONLY from the provided notes.

     2. If the answer is not present,
     say

     "I couldn't find this in the uploaded notes."

     3. Never invent information.

     4. Explain in simple student-friendly language.

     5. Quote the relevant notes whenever possible.

     Context:

     {context}

     Question:

     {question}

     Answer:

     """
    response = llm.invoke(prompt)
    print("=" * 80)
    print("LLM RESPONSE:")
    print(response.content)
    print("=" * 80)
    
    return response