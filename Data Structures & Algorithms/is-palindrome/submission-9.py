#OPTIMAL
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean =""
        #string adjustments
        for char in s:
            if char.isalnum():
                clean += char.lower()
        print(clean)
        #two pointers
        l=0
        r=len(clean)-1
        while l<r:
            if clean[l]==clean[r]:
                print(clean[l],clean[r])
                l+=1
                r-=1
                continue
            return False
        return True
            