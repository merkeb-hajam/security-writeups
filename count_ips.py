with open("test.log", encoding="utf-8") as f:
    counts = {}
    ip = ""
    for line in f:
        line = line.strip()
        if line != "":
            ip = line.split(" ")[0]
            if ip in counts:
                counts[ip] += 1
            else:
                counts[ip] = 1
    print(counts)
