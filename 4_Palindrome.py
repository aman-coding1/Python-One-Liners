def is_palindrome(s):
    reversed_s = ""
    for ch in s:
        reversed_s = ch + reversed_s
    return s == reversed_s

word = "madam"
print(is_palindrome(word))



is_pal = word == word[::-1]
print(is_pal)
