# MY OWN optimal solution
class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
           encoded+=str(len(string))+"#"+string
        return encoded
    #   String: 5#Hello5#World
    def decode(self, s: str) -> List[str]:
        store = []
        i = 0

        while i<len(s):
            j=i

            while s[j]!='#':
                j+=1

            length=int(s[i:j])

            store.append(s[j+1:j+1+length])

            i=j+1+length
        return store

            
            


            
            

        



        
         
        
        
