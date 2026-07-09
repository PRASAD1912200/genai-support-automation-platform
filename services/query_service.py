import difflib

def ask_question(user_question, data, category):
    # Filter by selected category
    filtered_data = [item for item in data if item["category"] == category]

    if not filtered_data:
        return "❌ No data found for this category"

    questions = [item["question"] for item in filtered_data]

    # Find closest match
    best_match = difflib.get_close_matches(user_question, questions, n=1, cutoff=0.3)

    if best_match:
        for item in filtered_data:
            if item["question"] == best_match[0]:
                return item["answer"]

    return "❌ No matching answer found in this category"