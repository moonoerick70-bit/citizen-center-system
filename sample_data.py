from client import Client
from datetime import datetime, timedelta

NAMES = [
    "Chanda Mwila", "Mwamba Banda", "Thandiwe Phiri", "Joseph Zulu", "Grace Tembo",
    "Peter Lungu", "Ruth Mbewe", "Daniel Sakala", "Mary Chileshe", "Brian Mulenga",
    "Esther Ngoma", "Patrick Daka", "Agnes Bwalya", "Kelvin Musonda", "Joyce Sampa",
    "Michael Kunda", "Faith Moyo", "Andrew Kapata", "Lydia Zimba", "Samuel Chola",
    "Mercy Siame", "David Nkhoma", "Rose Mutale", "James Nkonde", "Susan Mumba",
    "Robert Phiri", "Alice Banda", "Paul Chibwe", "Martha Zulu", "Charles Mwansa"
]
SERVICES = ["National Registration", "Birth Certificates", "Trading Permit",
            "Building Permit", "Business Registration", "Tax Services"]
PRIORITIES = ["normal", "urgent", "appointment"]

def create_sample_clients():
    now = datetime.now()
    records = []
    for i, name in enumerate(NAMES, start=1):
        request_time = (now - timedelta(minutes=i * 7)).isoformat(timespec="minutes")
        records.append(Client(
            f"CSC{i:03d}", name, f"097{1000000+i:07d}",
            SERVICES[(i-1) % len(SERVICES)],
            PRIORITIES[(i-1) % len(PRIORITIES)],
            request_time, "pending", "Desk " + str(((i-1) % 3) + 1)
        ))
    return records
