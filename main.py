import os
line = "Sorry, I drafted it at 9:14, laughed, and my brain filed it under 'sent' with the other 312 masterpieces."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
