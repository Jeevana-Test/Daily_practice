"""Write a Python function that returns the second largest number in a list.
Constraints:
- Do not use sorted()
- Do not use max() more than once
- Handle edge cases (duplicates, small lists)
"""

def second_largest(lst):
     if len(lst)<2:
         return None

     largest=max(lst)
     second=None
     for num in lst:
         if num != largest:
             if second is None or num > second:
                 second=num
     return second

nums=[10,20,20,5,6]
print(second_largest(nums))

""" Write a function in Python to check if a string is a palindrome.
Constraints:
- Ignore case
- Ignore spaces
- No slicing ([::-1] is not allowed)
- Must use a loop
Example:
Input: "A man a plan a canal Panama"
Output: True
"""
def check_palindrome(str):
    cleaned=""
    for s in str:
        if s !=" ":
            cleaned+=s.lower()
    left=0
    right=len(cleaned)-1

    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left+=1
        right-=1

    return True
Input="A man a plan a canal Panama"
print(check_palindrome(Input))

"""Write a Python function to remove duplicates from a list without using set() 
and preserve the original order.
"""

def remove_duplicates(lst):
    unique=[]
    for num in lst:
        if num not in unique:
            unique.append(num)
    return unique

nums=[1,3,44,5,3,2,22,44]
print(remove_duplicates(nums))

"""Write a Python function that counts the frequency
 of each character in a string and returns a dictionary."""

def count_frequency(str):
    frequency={}
    for char in str:
        if char in frequency:
            frequency[char]+=1
        else:
            frequency[char]=1
    return frequency
text="banana"
print(count_frequency(text))

"""Write a Python function to find the first non‑repeating character in a string."""

def non_repeating(text):
    freq={}
    for char in text:
        if char in freq:
            freq[char]+=1
        else:
            freq[char]=1
    for char in freq:
        if freq[char] ==1:
            return char
    return None

input="swiss"
print(non_repeating(input))

"""Write a Python function to reverse the words in a sentence."""

def reverse_word(input):
    chars=list(input)
    if len(chars)==1:
        return False
    left=0
    right=len(chars)-1

    while left <right:
         chars[left],chars[right] =chars[right],chars[left]
         left +=1
         right -=1
    return "".join(chars)
input="playeright and python"
print(reverse_word(input))

"""reversing the sentence"""
def reverse_sentence(txt):
    words=[]
    current=" "
    for word in txt:
        if word == " ":
            if current:
                words.append(current)
                current =" "
        else:
            current+=word
    if current:
        words.append(current)
    left = 0
    right = len(words) - 1

    while left < right:
        words[left], words[right] = words[right], words[left]
        left += 1
        right -= 1

    result=""
    for i in range(len(words)):
        result +=words[i]
        if i !=len(words)-1:
            result+=" "
    return result

