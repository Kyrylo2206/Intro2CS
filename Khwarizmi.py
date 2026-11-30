words = 100
days = 0
while words < 1000:
    forgotten = words * 0.02
    words = words - forgotten + 30
    days += 1
print("Days needed", days)
print("Words learned", round(words, 1))