import os

REVIEW = "Beautiful world, faulty body, no refunds: I hurt my back sneezing, then forgot why I stood up — ★★☆☆☆"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
