from datasets import load_dataset
from pymongo import MongoClient

uri = "mongodb+srv://asimon2_db_user:EfHVdjfRcE54pybM@cluster0.bkehau0.mongodb.net/"

client = MongoClient(uri)

db = client["pokemon_db"]
collection = db["cards"]

dataset = load_dataset("TheFusion21/PokemonCards")

cards = [dict(card) for card in dataset["train"]]

collection.insert_many(cards)

print(f"Inserted {len(cards)} cards.")