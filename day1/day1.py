from collections import Counter

NUM_IDS = 3

with open(r"day1\input.txt", "r", encoding="utf-8") as file:
    input = Counter(file.read().splitlines())

top_list = input.most_common(NUM_IDS)
print(top_list)

bottom_list = input.most_common()[:-NUM_IDS-1:-1]
print(bottom_list)