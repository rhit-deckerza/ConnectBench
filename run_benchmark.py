import requests
import json

def get_models():
    with open("models.txt", "r") as f:
        return f.read().splitlines()

def get_dataset():
    with open("data/dataset.json", "r") as f:
        return json.load(f)

def get_benchmark_results():
    with open("benchmark_results.json", "r") as f:
        return json.load(f)

def get_score(response, answers):
    response = [response.split(", ")[i*4:(i+1)*4] for i in range(4)]
    score = 0
    for answer in answers:
        for response_group in response:
            if sorted(answer) == sorted(response_group):
                score += 1
                break
    return score

def run_benchmark():
    models = get_models()
    dataset = get_dataset()
    results = get_benchmark_results()
    for model in models:
        if model not in results:
            results[model] = {}
        count = 0
        for key, datapoint in dataset.items():
            if key in results[model] and results[model][key]["response"] != "Error":
                print(f"Skipping {key} for {model} because it already has a result")
                continue
            print(f"Running {key} for {model}")
            try:
                words = datapoint["words"]
                answers = datapoint["answers"]
                prompt = "You are an expert player of the NYT Connections game. I will provide a list of 16 words. Your task is to group them into exactly 4 categories of 4 words each, where each category shares a common theme or connection. That theme/connection could be literal (same category) or playful (palindromes, homophones, letter shifts, etc.) Respond only with the 16 words, comma-separated, and sorted by group (e.g., word1, word2, word3, word4, word5, word6, word7, word8, ... ). Output nothing else—no explanations, labels, or extra text. Words: " + words
                response = requests.post(
                    url="https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": "Bearer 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",
                    },
                    data=json.dumps({
                        "model": model,
                        "messages": [
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    }),
                    timeout=360,
                    stream=True
                )
                print(response.json())
                result = {
                    "prompt": prompt,
                    "response": response.json()["choices"][0]["message"]["content"],
                    "answers": answers,
                    "score": get_score(response.json()["choices"][0]["message"]["content"], answers)
                }
            except:
                result = {
                    "prompt": prompt,
                    "response": "Error",
                    "answers": answers,
                    "score": 0
                }
            results[model][key] = result
            count += 1
            if count >= 10:
                break
    return results

new_results = run_benchmark()
with open("benchmark_results.json", "w") as f:
    json.dump(new_results, f, indent=4)
