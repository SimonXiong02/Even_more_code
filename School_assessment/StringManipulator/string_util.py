#This module contains string manipulation functions

def count_characters(text):
    return len(text)

def convert_upper(text):
    return text.upper()

def reverse_text(text):
    return text[::-1]

def is_palindrome(word):
    return word == word[::-1]