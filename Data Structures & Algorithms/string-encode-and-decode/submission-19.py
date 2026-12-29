class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ''
        for word in strs:
            encode += f"{len(word)}#%${word}"
        print(encode)
        return encode

    def decode(self, s: str) -> List[str]:
        decode = []
        if len(s)>0:
            strs = s.split("#%$")
            k = int(strs[0])
            for i in range(1, len(strs)-1):
                word = strs[i][:k]
                k = int(strs[i][k:])
                decode.append(word)
            decode.append(strs[-1])
        return decode
