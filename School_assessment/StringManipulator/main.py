#This file imports the string_util module to manipulate strings

import string_util

sentence = input("Enter a sentence : ")

print("Length : ", string_util.count_characters(sentence))
print("Uppercase : ", string_util.convert_upper(sentence))
print("Reversed : ", string_util.reverse_text(sentence))
print("Palindrom : ", string_util.is_palindrome(sentence))