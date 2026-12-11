line = "★★★★★ Great human: warm lap, reliable snacks, excellent door service, but walks are mysteriously delayed by a glowing rectangle; would live here forever."
print(line)
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
