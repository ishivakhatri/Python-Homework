with open("demo_file.txt", encoding="utf-8-sig") as source:
    lines = source.readlines()
print("Line count:", len(lines))
print("First line:", lines[0].strip())