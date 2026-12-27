class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""

        for char in s:
            if char.isalnum():
                clean += char.lower()

        length = len(clean)

        for i in range(length // 2):
            if clean[i] != clean[length - i - 1]:
                return False

        return True