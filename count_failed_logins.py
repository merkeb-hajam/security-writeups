with open("practice.log", encoding="utf-8") as f:
    counts = {}
    for line in f:
        line = line.strip()
        if "Failed password" in line:
            ip = line.split(" ")[-1]
            if ip in counts:
                counts[ip] += 1
            else:
                counts[ip] = 1
    top5 = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:5]
    
    for ip, count in top5:
        print(ip, count)
    

