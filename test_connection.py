from pymongo import MongoClient

uri = "CONNECTION STRING"

client = MongoClient(uri)

print(client.list_database_names())

print("Connected sucessfully!")
