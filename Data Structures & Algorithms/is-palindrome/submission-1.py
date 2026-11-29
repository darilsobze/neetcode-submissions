class Solution:
    def isPalindrome(self, s: str) -> bool:
        alpha_numS=""
        for ch in s:
            if ch.isalnum():
                alpha_numS+=ch
        if len(alpha_numS)==0:
            return True
        left=0
        right=len(alpha_numS)-1
        while left<right:
            if alpha_numS[left].lower() != alpha_numS[right].lower():
                return False
            else:
                left+=1
                right-=1
        return True



        
