import json

def get_results():
    with open("benchmark_results.json", "r") as f:
        return json.load(f)

def generate_scores():
    results = get_results()
    for model, data in results.items():
        total_score = 0
        total_questions = 0
        for result in data.values():
            if result["response"] == "Error":
                continue
            total_score += result["score"]
            total_questions += 4
        print(f"{model}: {total_score / total_questions}")

if __name__ == "__main__":
    generate_scores()