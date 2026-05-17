# inventory_data.py

# Insumos (Materias Primas)
# ml = mililitros, und = unidades
RAW_MATERIALS = [
    {"name": "Alcohol Etílico Perfumista", "unit": "ml", "stock": 5000, "category": "Base"},
    {"name": "Esencia de Lavanda", "unit": "ml", "stock": 500, "category": "Esencia"},
    {"name": "Esencia de Vainilla", "unit": "ml", "stock": 500, "category": "Esencia"},
    {"name": "Esencia de Sándalo", "unit": "ml", "stock": 300, "category": "Esencia"},
    {"name": "Fijador Especial", "unit": "ml", "stock": 1000, "category": "Aditivo"},
    {"name": "Frasco de Vidrio 50ml", "unit": "und", "stock": 100, "category": "Envase"},
    {"name": "Frasco de Vidrio 100ml", "unit": "und", "stock": 50, "category": "Envase"}
]

# Productos Terminados (Perfumes con Receta)
PERFUMES = [
    {
        "name": "Brisa de Lavanda (50ml)",
        "price": 350.00,
        "stock": 10,
        "category": "Floral",
        "recipe": [
            {"material": "Alcohol Etílico Perfumista", "amount": 40},
            {"material": "Esencia de Lavanda", "amount": 8},
            {"material": "Fijador Especial", "amount": 2},
            {"material": "Frasco de Vidrio 50ml", "amount": 1}
        ]
    },
    {
        "name": "Noche de Sándalo (100ml)",
        "price": 650.00,
        "stock": 5,
        "category": "Amaderado",
        "recipe": [
            {"material": "Alcohol Etílico Perfumista", "amount": 80},
            {"material": "Esencia de Sándalo", "amount": 15},
            {"material": "Fijador Especial", "amount": 5},
            {"material": "Frasco de Vidrio 100ml", "amount": 1}
        ]
    },
    {
        "name": "Dulce Vainilla (50ml)",
        "price": 320.00,
        "stock": 15,
        "category": "Dulce",
        "recipe": [
            {"material": "Alcohol Etílico Perfumista", "amount": 42},
            {"material": "Esencia de Vainilla", "amount": 6},
            {"material": "Fijador Especial", "amount": 2},
            {"material": "Frasco de Vidrio 50ml", "amount": 1}
        ]
    }
]
