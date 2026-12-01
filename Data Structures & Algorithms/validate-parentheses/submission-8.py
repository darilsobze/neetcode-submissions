class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 ==1:
            return False
        dic={
            ']':'[',
            ')':'(',
            '}':'{'
        }
        stack=[]

        for ch in s:
            if ch == '(' or ch =='{' or ch=='[':
                stack.append(ch)
            elif stack and stack[-1] == dic[ch]:
                stack.pop()
            else:
                return False
        if stack:
            return False
        else:
            return True
            

