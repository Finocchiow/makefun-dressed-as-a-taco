import os

LINE = "I quit: you moved my litter box twice, fed me diet kibble, and let the toddler dress me as a taco. Respectfully, Miso"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
