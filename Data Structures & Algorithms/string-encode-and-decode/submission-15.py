# MY OWN optimal solution
class Solution:

    def encode(self, strs: List[str]) -> str:
        # empty encoded string: "encoded"
        encoded = ""
        # go through each str in list strs
        for string in strs:
            #get len of str and add that to encoded, delimiter #, and word itself
            encoded+=str(len(string))+"#"+string
        print(encoded)
        return encoded
             
    def decode(self, s: str) -> List[str]:
        length=0
        decoded=[]
        i=0
        while i<len(s):
            if s[i].isdigit():
                length=length*10+int(s[i])
                i+=1
            if s[i]=="#":
                decoded.append(s[i+1:i+1+length])
                i+=(length+1)
                length=0
        return decoded
            
                

