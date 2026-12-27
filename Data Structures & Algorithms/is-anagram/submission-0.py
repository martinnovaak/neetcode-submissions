class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return getCharacters(s) == getCharacters(t)


def getCharacters(word: str) -> dict:
        characters = {}
        for ch in word:
            characters[ch] = 1 + characters.get(ch, 0)

        return characters