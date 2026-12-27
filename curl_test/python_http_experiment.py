import json
from pathlib import Path


data_file = Path(__file__).parent / "user.json"

with open(data_file, "r", encoding="utf-8") as f:
    loaded_data_dict = json.load(f)


print(loaded_data_dict["public_repos"])
