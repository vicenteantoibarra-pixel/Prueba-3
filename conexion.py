from pymongo import MongoClient

cliente = MongoClient("localhost", 27017)
db = cliente["clinica_veterinaria"]
mascotas = db["mascotas"]
