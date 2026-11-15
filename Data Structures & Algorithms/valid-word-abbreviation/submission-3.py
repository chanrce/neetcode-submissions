class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        # initialize two pointers
        p1 = 0
        p2 = 0

        # p1 through word and p2 through abbr
        while p1 < len(word) and p2 < len(abbr):

            # if characters match, move both pointers
            if word[p1] == abbr[p2]:
                p1 += 1
                p2 += 1
                continue

            # if abbr has a digit, skip that many letters in word
            if abbr[p2].isdigit():

                # leading zeros are not allowed
                if abbr[p2] == "0":
                    return False

                num = 0

                # build the full number in case there are multiple digits
                while p2 < len(abbr) and abbr[p2].isdigit():
                    num = num * 10 + int(abbr[p2])
                    p2 += 1

                # skip num characters in word
                p1 += num

                # go to next iteration of loop to recompare
                continue

            else:
                return False

        # both pointers must reach the end
        return p1 == len(word) and p2 == len(abbr)