import pandas as pd
import random

products = [
    ("PlayStation 5", 32000, 49990, [
        "Gaming performance is extremely smooth",
        "Graphics quality is outstanding",
        "Console heats up during long sessions",
        "Controller feedback feels immersive",
        "Price is high but worth it",
        "Packaging was damaged during delivery",
        "Occasional lag noticed",
        "Very satisfied with gaming experience"
    ]),
    ("Cetaphil Facewash", 120, 349, [
        "Very gentle on sensitive skin",
        "Helped reduce acne",
        "Does not foam much",
        "Dermatologist recommended",
        "Caused slight dryness",
        "Works well for daily use",
        "Price feels reasonable",
        "Skin feels clean and hydrated"
    ]),
    ("MuscleBlaze Protein Powder", 950, 2199, [
        "Mixes well and tastes good",
        "Helps muscle recovery",
        "Caused slight bloating",
        "Protein quality feels authentic",
        "Packaging issue noticed",
        "Results visible after weeks",
        "Good value for money",
        "Digestion is smooth"
    ])
]

data = []

for product, cost, price, reviews in products:
    for _ in range(500):
        review = random.choice(reviews)
        rating = random.randint(1,5)
        sales = random.randint(1500,4500)
        returns = random.randint(20,400)

        data.append([
            product,
            review,
            rating,
            sales,
            returns,
            cost,
            price
        ])

df = pd.DataFrame(data, columns=[
    "product_name","review_text","rating",
    "sales","returns","manufacturing_cost","price"
])

df.to_csv("final_1500_product_dataset.csv", index=False)
print("✅ 1500-entry dataset generated")
