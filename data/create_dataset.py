import json
import random
with open("ConnectionsFinalDataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(len(data))
# output_data = {}
# for item in data:
#     output_data[item["date"].replace("/", "")] = {
#         "words": ", ".join(random.sample(item["words"], len(item["words"]))),
#         "answers": [item["answers"][0]["words"], item["answers"][1]["words"], item["answers"][2]["words"], item["answers"][3]["words"]]
#     }
    
# with open("dataset.json", "w", encoding="utf-8") as f:
#     json.dump(output_data, f, ensure_ascii=False, indent=4)


