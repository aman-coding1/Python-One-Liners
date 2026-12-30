def remove_duplicates(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
nums = [1, 2, 2, 3, 1, 4]
print(remove_duplicates(nums))

#One Line
unique = list(dict.fromkeys(nums))
print(unique)