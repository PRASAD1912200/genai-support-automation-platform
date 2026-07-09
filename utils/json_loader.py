import json


def load_json(file):
    data = json.load(file)

    texts = []

    def extract_text(obj):
        if isinstance(obj, dict):
            for v in obj.values():
                extract_text(v)
        elif isinstance(obj, list):
            for item in obj:
                extract_text(item)
        else:
            texts.append(str(obj))

    extract_text(data)

    return texts