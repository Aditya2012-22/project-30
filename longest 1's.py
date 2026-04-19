n = int(input("Enter a number: "))

count = 0
result = 0

while n > 0:
    if n % 2 == 1:
        count += 1
    else:
        if count > result:
            result = count
        count = 0
    n = n // 2

if count > result:
    result = count

print("Longest consecutive 1's:", result)