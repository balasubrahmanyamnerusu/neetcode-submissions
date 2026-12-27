class Solution:
    def isPalindrome(self, s: str) -> bool:
        str1=""
        for char in s:
            if char.isalnum():
                str1+=char
        n=len(str1)
        for i in range(n//2):
            if str1[i].lower()==str1[-1*(i+1)].lower():
                continue
            return False
        return True
        