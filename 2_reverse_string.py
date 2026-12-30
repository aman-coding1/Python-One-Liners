def reverse_string(s):
    result = ""
    for ch in s:
        result = ch + result
    return result
text = "hello"
print(reverse_string(text))

#1 line
reversed_str = text[::-1]
print(reversed_str)