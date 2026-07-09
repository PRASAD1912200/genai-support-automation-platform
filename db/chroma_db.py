import chromadb
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client_openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

client = chromadb.Client()
collection = client.get_or_create_collection(name="support_bot")


def get_embedding(text):
    response = client_openai.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def add_data(texts):
    embeddings = [get_embedding(t) for t in texts]
    ids = [str(i) for i in range(len(texts))]

    collection.add(
        documents=texts,
        embeddings=embeddings,
        ids=ids
    )


def query_data(query):
    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results["documents"][0]


def clear_data():
    ids = collection.get()["ids"]
    if ids:
        collection.delete(ids=ids)