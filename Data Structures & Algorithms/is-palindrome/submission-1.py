class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = s.lower().replace(" ", "")
        word = "".join(letter for letter in word if letter.isalpha() or letter.isdigit())
        return word == word[::-1]
        