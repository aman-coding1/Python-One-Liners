number = 12345
total = 0
for digit in str(number):
    total += int(digit)
print(total)

digit_sum = sum(int(d) for d in str(number))
print(digit_sum)
