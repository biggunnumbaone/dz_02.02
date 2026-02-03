s = input()
counts = {}
for char in s:
    counts[char] = counts.get(char, 0) + 1
max_count = max(counts.values())
print(max_count)