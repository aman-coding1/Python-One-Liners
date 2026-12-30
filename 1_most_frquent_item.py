from collections import Counter

def most_frequent(lst):
    counts = Counter(lst)
    return counts.most_common(1)[0][0]

numbers = [1, 3, 2, 3, 4, 3, 2]
print(most_frequent(numbers))

# 1 line

most_common = Counter(numbers).most_common(1)[0][0]
print(most_common)