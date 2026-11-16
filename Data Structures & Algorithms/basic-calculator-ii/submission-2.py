class Solution:
    def calculate(self, s: str) -> int:
        # s="3+2*2"
        stack=[]
        #current number
        num=0
        prev_op='+'
        s=s.replace(" ","")

        #start at first character
        i=0

        while i<len(s):
            #build up current number
            if s[i].isdigit():
                num=num*10+int(s[i])
            #if operator or end of string, process prev operator
            if s[i] in "+-*/" or i==len(s)-1:
                if prev_op=="+":
                    stack.append(num)
                elif prev_op=="-":
                    stack.append(-num)
                elif prev_op =="*":
                    prev=stack.pop()
                    stack.append(prev*num)
                elif prev_op=="/":
                    prev=stack.pop()
                    stack.append(int(prev/num))
                
                #update operator and reset number
                prev_op=s[i]
                num=0
            i+=1
        return sum(stack)

