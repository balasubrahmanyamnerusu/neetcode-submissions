class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for word in strs:
            key = [0 for _ in range(26)]
            for c in word:
                key[97-ord(c)] += 1
            t = tuple(key)
            if t in d:
                d[t].append(word)
            else:
                d[t] = [word]
        return [value for value in d.values()]

        