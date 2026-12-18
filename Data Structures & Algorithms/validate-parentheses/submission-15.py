class Solution:
    def isValid(self, s: str) -> bool:
        # create stack
        stack = []
        # create hashmap with open and close
        hashmap={"(":")","{":"}", "[":"]"}
        # go through each char in s:
        for char in s:
            # add open parentheses to stack if in hashmap
            if char in hashmap:
                stack.append(char)
            # else must be closing parentheses
            # receiving "}", checking against stack opening "{"
            elif stack and char==hashmap[stack[-1]]:
                stack.pop()
            else:
                return False
        return not stack