s = input().lower()
unli = "aeiou"
count = 0

for ch in s:
    if ch in unli:
        count += 1

print(count)
