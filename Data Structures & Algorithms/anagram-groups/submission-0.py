class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = []
        anagram_hash = {}

        for string in strs:
            key = "".join(sorted(string))
            if key not in anagram_hash:
                anagram_hash[key] = []

            anagram_hash[key].append(string)

        for _, anagram_group in anagram_hash.items():
            anagram_groups.append(anagram_group)

        return anagram_groups