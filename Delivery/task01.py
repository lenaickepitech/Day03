import os
import json


def import_data(db, data_path: str):
    for filename in os.listdir(data_path):
        if filename.endswith(".json"):
            collection_name = filename.replace(".json", "")
            collection = db[collection_name]

            file_path = os.path.join(data_path, filename)

            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

                if isinstance(data, list):
                    collection.insert_many(data)
                else:
                    collection.insert_one(data)