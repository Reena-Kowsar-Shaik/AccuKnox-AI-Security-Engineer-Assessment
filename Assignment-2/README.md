
# Assignment 2 – AI and LLM Concepts

## 1. Self-Assessment

| Technology | Rating |
|---|---|
| Large Language Models (LLM) | B |
| Deep Learning | B |
| Artificial Intelligence | B |
| Machine Learning | B |

**Rating explanation:**
I have practical knowledge of these technologies through academic learning, self-learning, and project development. I can implement basic solutions independently and can work on more complex tasks with guidance.

## 2. Key Components of an LLM Chatbot

The main components of an LLM-based chatbot are:

1. **User Interface:** Allows users to enter questions and view responses.
2. **Backend:** Receives user requests and manages application logic.
3. **LLM:** Understands user queries and generates responses.
4. **Prompt Engineering:** Provides instructions and context to guide the LLM.
5. **Conversation Memory:** Maintains relevant previous interactions.
6. **Vector Database:** Stores and retrieves relevant information using embeddings.
7. **RAG (Retrieval-Augmented Generation):** Retrieves relevant documents and provides context to the LLM.
8. **Security and Monitoring:** Handles authentication, input validation, access control, and response monitoring.

**High-level approach:**

First, the user submits a query through the interface. The backend processes the query and retrieves relevant information from the vector database when required. The retrieved context and user query are passed to the LLM. The LLM generates a response, which is returned to the user through the interface.

## 3. Vector Database

A vector database stores data as numerical vectors called embeddings. These embeddings represent the semantic meaning of text, images, or other information.

It supports similarity searches to retrieve information that is conceptually related to a user's query, even when the exact keywords are different.

**My choice: ChromaDB**

For a small or medium-sized RAG-based chatbot, I would choose ChromaDB because:

- It is easy to integrate with Python applications.
- It supports storing and searching embeddings.
- It is suitable for prototypes and development.
- It integrates with common embedding and LLM frameworks.

For example, in a document-question-answering chatbot, documents can be split into chunks, converted into embeddings, and stored in ChromaDB. When a user asks a question, the system retrieves the most relevant chunks and passes them to the LLM to generate a contextual answer.
