with open("test.txt", encoding="utf-8") as f:
    word = input("Enter the word: ")
    counter = 0
    for line in f:
        if word in line:
            print(line.strip())
            counter += 1
    print(counter)