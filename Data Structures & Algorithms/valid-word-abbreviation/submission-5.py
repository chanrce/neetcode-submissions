class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        w, a = len(word), len(abbr)
        i = j = 0

        while i < w and j < a:
            if abbr[j] == '0':
                return False

            if word[i] == abbr[j]:
                i, j = i + 1, j + 1
            elif abbr[j].isalpha():
                return False
            else:
                subLen = 0
                while j < a and abbr[j].isdigit():
                    subLen = subLen * 10 + int(abbr[j])
                    j += 1
                i += subLen

        return i == w and j == a