"""import os
def say(text):
    os.system(f"say {text}")
if __name__=='__main__':
    print("pycharm")
    say("hi this is ")"""


# Python 3 program to find the longest repeated
# non-overlapping substring

# Returns the longest repeating non-overlapping
# substring in str
def is_palindrome(s, start, end):
    # Check if the substring s[start:end+1] is a palindrome
    while start < end:
        if s[start] != s[end]:
            return False
        start += 1
        end -= 1
    return True

def findLongestPalindromeRecursive(s, start, end):
    # Base case: if the string is of length 0 or 1
    if start >= end:
        return 0

    # Recursive case: try all substrings s[start:end+1]
    max_len = 0
    for i in range(start, end):
        for j in range(i + 1, end + 1):
            if is_palindrome(s, i, j):
                # Check if the forward and backward substrings do not overlap
                # Make sure the backward part doesn't overlap the forward one
                if j + (j - i) < len(s) and s[i:j+1] == s[j+1:j+1 + (j - i)]:
                    max_len = max(max_len, j - i + 1)

    return max(max_len, findLongestPalindromeRecursive(s, start + 1, end))

# Example usage:
s = "DYNAMICPROGRAMMINGMANYTIMES"
print(findLongestPalindromeRecursive(s, 0, len(s) - 1))
