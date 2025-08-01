import json
from pymongo import MongoClient

client = MongoClient(
    "mongodb+srv://shumon77:12121212zx@cluster0.ajhwhdl.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
)

db = client["quotes_db"]
quotes_collection = db["quotes"]
authors_collection = db["authors"]

with open("quotes.json", "r", encoding="utf-8") as f:
    quotes = json.load(f)
    quotes_collection.delete_many({})
    quotes_collection.insert_many(quotes)

with open("authors.json", "r", encoding="utf-8") as f:
    authors = [json.loads(line) for line in f]
    authors_collection.delete_many({})
    authors_collection.insert_many(authors)

print("Данные успешно загружены в MongoDB Atlas!")
