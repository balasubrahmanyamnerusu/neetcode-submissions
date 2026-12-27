import re
class Solution:

    def encode(self, strs: List[str]) -> str:
        str1 = ""
        for s in strs:
            str1+=f"{len(s)}#%${s}"
        print(str1)
        return str1

    def decode(self, s: str) -> List[str]:
        strs = []
        if len(s)>0:
            words = s.split('#%$')
            k = int(words[0])
            for i in range(1, len(words)-1):
                strs.append(words[i][:k])
                k = int(words[i][k:])
            strs.append(words[-1])
        return strs
