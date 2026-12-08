class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        left=0
        max_len=1
        seen= {s[0]:0}
        for right in range(1,len(s)):
            if s[right] in seen:
                left=max(left,seen[s[right]]+1)
                
            seen[s[right]] = right
            max_len= max(max_len, right-left+1)
            
        return max_len

            
                