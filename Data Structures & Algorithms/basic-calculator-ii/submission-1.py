class Solution:
    def calculate(self, s: str) -> int:
        # s = "3+2*2"
        # initialize stack, current number, and previous operator, remove spaces from expression
        stack = []
        num = 0
        op = '+'
        s = s.replace(' ', '')

        # i=0 to start at the first character
        i = 0
        # keep on looping until we process all chars
        while i < len(s):

            # build number (handles multiple digits)
            if s[i].isdigit():
                num = num * 10 + int(s[i])

            # if operator or end of string, process previous operator
            if not s[i].isdigit() or i == len(s) - 1:
                if op == '+':
                    stack.append(num)
                elif op == '-':
                    stack.append(-num)
                elif op == '*':
                    prev = stack.pop()
                    stack.append(prev * num)
                elif op == '/':
                    prev = stack.pop()
                    stack.append(int(prev / num))

                # update operator and reset number
                op = s[i]
                num = 0

            i += 1

        # add all values in stack
        return sum(stack)
