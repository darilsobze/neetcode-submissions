class Solution:

    def encode(self, strs: List[str]) -> str:
        result=""
        for word in strs:
            encoded_word=""
            for i in range(len(word)):
                encoded_word+=word[len(word)-1-i]
            result= result+encoded_word+"|abc/#|"
        return result
    def decode(self, s: str) -> List[str]:
        list_of_reversed_word= s.split("|abc/#|")
        result=[]
        for word in list_of_reversed_word[:-1]:
            normal_word=""
            for i in range(len(word)):
                normal_word+=word[len(word)-1-i]
            result.append(normal_word)
        return result