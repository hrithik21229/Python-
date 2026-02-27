for i in range(10):
    if i == 5:
        break
    print(i)
print("---")
count = 0
while True:
    if count == 3:
        break
    print(f"Count: {count}")
    count += 1
print("---")
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(f"i={i}, j={j}")