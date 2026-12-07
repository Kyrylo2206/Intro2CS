irregulars = {"child": "children", "mouse": "mice"}
words = ["bus", "box", "city", "cat", "day", "buzz", "child", "mouse"]
plurals = []
for word in words:
    if word in irregulars:
        plural = irregulars[word]
    elif word[-1] in ("s", "x", "z"):
        plural = word + "es"
    elif word[-1] == "y" and word[-2] not in "aeiou":
        plural = word[:-1] + "ies"
    else:
        plural = word + "s"
    print(word, "-", plural)
    plurals.append(plural)
for plural in plurals:
    vowels = 0
    for letter in plural:
        if letter in "aeoui":
            vowels +=1
    print(plural, "has", vowels, "vowels")
total = 0
index = 0
while total < 30 and index < len(plurals):
    total += len(plurals[index])
    index += 1
print("Total length", total)
print("Needed plurals", index)