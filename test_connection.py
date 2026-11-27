from pymongo import MongoClient

uri = "mongodb+srv://asimon2_db_user:EfHVdjfRcE54pybM@cluster0.bkehau0.mongodb.net/"

client = MongoClient(uri)

print(client.list_database_names())

print("Connected sucessfully!")