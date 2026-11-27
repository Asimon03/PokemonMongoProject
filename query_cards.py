from pymongo import MongoClient

uri = "CONNECTION STRING"

client = MongoClient(uri)

db = client["pokemon_db"]
collection = db["cards"]

card = collection.find_one()

#print(card)

print(collection.find_one())
