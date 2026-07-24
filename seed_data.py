from datetime import datetime
from conexion import mascotas

mascotas.delete_many({})

datos = [
    {
        "nombre": "Rocky",
        "especie": "Perro",
        "raza": "Labrador",
        "peso_kg": 28.5,
        "activo": True,
        "fecha_nacimiento": datetime(2020, 5, 10),
        "dueño": {
            "nombre": "Carlos Perez",
            "telefono": "+56912345678",
            "direccion": "Av. Concha y Toro 456, Puente Alto"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2023, 3, 1), "tipo": "Vacuna", "descripcion": "Vacuna antirrabica", "veterinario": "Dra. Soto", "costo": 15000},
            {"fecha": datetime(2024, 6, 15), "tipo": "Control", "descripcion": "Chequeo anual", "veterinario": "Dr. Muñoz", "costo": 20000}
        ]
    },
    {
        "nombre": "Michi",
        "especie": "Gato",
        "raza": "Siames",
        "peso_kg": 4.2,
        "activo": True,
        "fecha_nacimiento": datetime(2021, 8, 22),
        "dueño": {
            "nombre": "Fernanda Rojas",
            "telefono": "+56923456789",
            "direccion": "Camino El Peral 789, La Florida"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2023, 11, 10), "tipo": "Esterilizacion", "descripcion": "Cirugia esterilizacion", "veterinario": "Dra. Soto", "costo": 45000}
        ]
    },
    {
        "nombre": "Toby",
        "especie": "Perro",
        "raza": "Beagle",
        "peso_kg": 12.0,
        "activo": True,
        "fecha_nacimiento": datetime(2019, 2, 3),
        "dueño": {
            "nombre": "Carlos Perez",
            "telefono": "+56912345678",
            "direccion": "Av. Concha y Toro 456, Puente Alto"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2022, 4, 18), "tipo": "Vacuna", "descripcion": "Vacuna multiple", "veterinario": "Dr. Muñoz", "costo": 18000},
            {"fecha": datetime(2024, 1, 5), "tipo": "Cirugia", "descripcion": "Extraccion cuerpo extraño", "veterinario": "Dra. Soto", "costo": 120000}
        ]
    },
    {
        "nombre": "Luna",
        "especie": "Gato",
        "raza": "Persa",
        "peso_kg": 3.8,
        "activo": False,
        "fecha_nacimiento": datetime(2018, 12, 1),
        "dueño": {
            "nombre": "Javiera Torres",
            "telefono": "+56934567890",
            "direccion": "Pje Los Aromos 12, San Bernardo"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2021, 7, 20), "tipo": "Control", "descripcion": "Chequeo dental", "veterinario": "Dr. Muñoz", "costo": 25000}
        ]
    },
    {
        "nombre": "Simba",
        "especie": "Gato",
        "raza": "Naranjo Comun",
        "peso_kg": 5.1,
        "activo": True,
        "fecha_nacimiento": datetime(2022, 3, 14),
        "dueño": {
            "nombre": "Javiera Torres",
            "telefono": "+56934567890",
            "direccion": "Pje Los Aromos 12, San Bernardo"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2023, 9, 9), "tipo": "Vacuna", "descripcion": "Vacuna triple felina", "veterinario": "Dra. Soto", "costo": 16000}
        ]
    },
    {
        "nombre": "Max",
        "especie": "Perro",
        "raza": "Bulldog Frances",
        "peso_kg": 11.5,
        "activo": True,
        "fecha_nacimiento": datetime(2020, 10, 30),
        "dueño": {
            "nombre": "Ignacio Vargas",
            "telefono": "+56945678901",
            "direccion": "Av. Gabriela 234, Puente Alto"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2024, 2, 14), "tipo": "Control", "descripcion": "Control de peso", "veterinario": "Dr. Muñoz", "costo": 12000},
            {"fecha": datetime(2024, 8, 1), "tipo": "Vacuna", "descripcion": "Refuerzo anual", "veterinario": "Dra. Soto", "costo": 15000}
        ]
    },
    {
        "nombre": "Nala",
        "especie": "Perro",
        "raza": "Golden Retriever",
        "peso_kg": 30.2,
        "activo": True,
        "fecha_nacimiento": datetime(2021, 1, 17),
        "dueño": {
            "nombre": "Ignacio Vargas",
            "telefono": "+56945678901",
            "direccion": "Av. Gabriela 234, Puente Alto"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2023, 5, 5), "tipo": "Vacuna", "descripcion": "Vacuna antirrabica", "veterinario": "Dr. Muñoz", "costo": 15000}
        ]
    },
    {
        "nombre": "Coco",
        "especie": "Ave",
        "raza": "Loro Yaco",
        "peso_kg": 0.4,
        "activo": True,
        "fecha_nacimiento": datetime(2019, 6, 9),
        "dueño": {
            "nombre": "Fernanda Rojas",
            "telefono": "+56923456789",
            "direccion": "Camino El Peral 789, La Florida"
        },
        "historial_tratamientos": [
            {"fecha": datetime(2022, 12, 3), "tipo": "Control", "descripcion": "Chequeo plumaje", "veterinario": "Dra. Soto", "costo": 10000}
        ]
    }
]

resultado = mascotas.insert_many(datos)
print("Se insertaron", len(resultado.inserted_ids), "documentos")
