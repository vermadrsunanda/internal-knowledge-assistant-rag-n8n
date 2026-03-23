import os
from dotenv import load_dotenv
from openai import OpenAI
import chromadb

from load_docs import load_documents
from chunk_docs import chunk_documents


load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHROMA_DB_PATH = "db/chroma_store"
COLLECTION_NAME = "internal_docs"


def get_embedding(client: OpenAI, text: str) -> list[float]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def main():
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY not found in .env file.")

    client = OpenAI(api_key=OPENAI_API_KEY)

    print("Loading documents...")
    documents = load_documents()

    if not documents:
        print("No documents found in data/sample_docs.")
        return

    print(f"Loaded {len(documents)} document(s).")

    print("Chunking documents...")
    chunked_docs = chunk_documents(documents)
    print(f"Created {len(chunked_docs)} chunk(s).")

    print("Connecting to ChromaDB...")
    chroma_client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
    collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)

    ids = []
    embeddings = []
    metadatas = []
    texts = []

    for doc in chunked_docs:
        embedding = get_embedding(client, doc["text"])

        ids.append(doc["id"])
        embeddings.append(embedding)
        texts.append(doc["text"])
        metadatas.append(
            {
                "file_name": doc["file_name"],
                "source_path": doc["source_path"],
                "doc_type": doc["doc_type"],
                "chunk_index": doc["chunk_index"],
            }
        )

    print("Saving chunks to ChromaDB...")
    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=texts,
        metadatas=metadatas,
    )

    print("Ingestion complete.")
    print(f"Collection '{COLLECTION_NAME}' now contains {collection.count()} chunks.")


if __name__ == "__main__":
    main()