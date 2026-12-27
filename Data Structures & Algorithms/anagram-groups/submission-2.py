class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for anagram in strs:
            hash1 = ''.join(sorted(list(anagram)))
            if hash1 in d:
                d[hash1].append(anagram)
            else:
                d[hash1] = [anagram]
        return [value for value in d.values()]

        