a = int(input("Enter a number: "))

count = 0
count_ = 0

while a > 0:
    if a & 1 == 1:
        count += 1
    else:
        count_ += 1
    a >>= 1

print(f"There are {count} 1's, and {count_} 0's.")