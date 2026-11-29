class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for word in strs:
            count=[0]*26
            for cha in word:
                position= ord(cha)-ord('a')
                count[position]+=1
            dic[tuple(count)].append(word)
        result=[]
        for anagram in dic:
            result.append(dic[anagram])
        return result

            

        