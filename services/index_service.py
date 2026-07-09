from db.chroma_db import add_data, clear_data
from utils.json_loader import load_json


def index_json(file):
    clear_data()

    texts = load_json(file)

    # Chunking
    chunks = []
    for t in texts:
        if len(t) > 300:
            for i in range(0, len(t), 300):
                chunks.append(t[i:i+300])
        else:
            chunks.append(t)

    add_data(chunks)

    return len(chunks)