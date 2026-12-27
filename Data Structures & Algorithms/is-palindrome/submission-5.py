class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=len(s)
        left,right = 0,n-1
        while left<right:
            while not s[left].isalnum() and left<right:
                left+=1
            while not s[right].isalnum() and left<right:
                right-=1
            if s[left].lower()==s[right].lower():
                left+=1
                right-=1
                continue
            return False
        return True
        