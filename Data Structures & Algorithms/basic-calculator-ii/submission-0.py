class Solution:
    def calculate(self, s: str) -> int:
        # initialize stack, current number, and previous operator
        stack = []
        num = 0
        op = '+'
        s = s.replace(' ', '')

        i = 0
        while i < len(s):
            ch = s[i]

            # build number (handles multiple digits)
            if ch.isdigit():
                num = num * 10 + int(ch)

            # if operator or end of string, process previous operator
            if not ch.isdigit() or i == len(s) - 1:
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
                op = ch
                num = 0

            i += 1

        # add all values in stack
        return sum(stack)
