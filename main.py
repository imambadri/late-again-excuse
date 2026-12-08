import os

LINE = "Sorry I'm late — I was ready on time, but my cat fell asleep on my shoes and moving her felt like a crime."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
