from pymongo import MongoClient

uri = "mongodb+srv://asimon2_db_user:EfHVdjfRcE54pybM@cluster0.bkehau0.mongodb.net/"

client = MongoClient(uri)

db = client["pokemon_db"]
collection = db["cards"]

card = collection.find_one()

#print(card)

print(collection.find_one())