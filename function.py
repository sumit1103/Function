#list of numbers and returns the sum of all elements.
def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Example usage
nums = [10, 20, 30, 40]
print("Sum of list:", sum_of_list(nums))
# example 2 Function to check if a number is even or odd

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

# Test
print(is_even(10))  # True
print(is_even(7))   # False
#example 3Find the largest element in a list
def largest_element(lst):
    max_num = lst[0]   # assume first element is largest
    for num in lst:
        if num > max_num:
            max_num = num
    return max_num

# Test
print(largest_element([5, 8, 2, 10, 3]))  # 10
#example 4 Count the frequency of each character in a string
def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

# Test
print(char_frequency("programming"))
#Find factorial without recursion
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Test
print(factorial(6))  # 720
#Reverse words in a sentence
def reverse_words(sentence):
    words = sentence.split()
    reversed_words = []
    for word in words:
        reversed_words.append(word[::-1])
    return " ".join(reversed_words)

# Test
print(reverse_words("Hello World"))  # "olleH dlroW"
