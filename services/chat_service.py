from db.chroma_db import query_data
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def get_answer(query):
    docs = query_data(query)

    context = "\n".join(docs)

    prompt = f"""
You are a customer support assistant.

Answer the question using ONLY the context below.

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    return answer, docs