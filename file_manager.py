import csv, json, os

class FileManager:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        self.json_path = os.path.join(data_dir, "clients.json")
        self.csv_path = os.path.join(data_dir, "clients.csv")
        self.index_path = os.path.join(data_dir, "client_id_index.json")

    def save(self, clients):
        rows = [c.to_dict() for c in clients]
        with open(self.json_path, "w", encoding="utf-8") as file:
            json.dump(rows, file, indent=4)
        if rows:
            with open(self.csv_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
                writer.writeheader(); writer.writerows(rows)
        else:
            with open(self.csv_path, "w", newline="", encoding="utf-8") as file:
                file.write("")
        index = {row["client_id"]: i for i, row in enumerate(rows)}
        with open(self.index_path, "w", encoding="utf-8") as file:
            json.dump(index, file, indent=4)

    def load(self, Client):
        if not os.path.exists(self.json_path):
            return []
        with open(self.json_path, "r", encoding="utf-8") as file:
            return [Client.from_dict(row) for row in json.load(file)]

    def indexed_lookup(self, client_id, Client):
        if not os.path.exists(self.index_path) or not os.path.exists(self.json_path):
            return None
        with open(self.index_path, "r", encoding="utf-8") as file:
            index = json.load(file)
        position = index.get(str(client_id))
        if position is None:
            return None
        with open(self.json_path, "r", encoding="utf-8") as file:
            rows = json.load(file)
        if position >= len(rows):
            return None
        return Client.from_dict(rows[position])
