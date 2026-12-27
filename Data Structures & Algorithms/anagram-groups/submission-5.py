class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for anagram in strs:
            key = [0 for i in range(26)]
            for char in anagram:
                key[ord(char)-97] += 1
            # print(key)
            hash1 = tuple(key)
            if hash1 in d:
                d[hash1].append(anagram)
            else:
                d[hash1] = [anagram]
        return [value for value in d.values()]

        