#OPTIMAL SOLUTION - CUSTOMIZED
class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        #two pointers
        p1=0
        p2=0
        #go thru each word
        while p1<len(word) and p2<len(abbr):
            #if 0 return false
            if abbr[p2]=='0':
                return False
            #if letters same, increment pointers
            elif word[p1]==abbr[p2]:
                p1+=1
                p2+=1
            #if not same, return false
            elif abbr[p2].isalpha() and abbr[p2]!=word[p1]:
                return False
            #if digit, inc p1 by that amount
            else:
                skip=0
                while p2<len(abbr) and abbr[p2].isdigit():
                    skip=skip*10+int(abbr[p2])
                    p2+=1
                p1+=skip
        # return if reached the end of each word
        return p1==len(word) and p2==len(abbr)