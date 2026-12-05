with open("test.log", encoding="utf-8") as f:
    counts = {}
    for line in f:
        line = line.strip()
        if line != "":
            ip = line.split(" ")[0]
            if ip in counts:
                counts[ip] += 1
            else:
                counts[ip] = 1
    top5 = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:5]
    
    for ip, count in top5:
        print(ip, count)
    

