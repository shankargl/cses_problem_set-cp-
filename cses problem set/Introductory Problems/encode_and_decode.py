class Solution:
    def encode(self, arr):
        # write your logic to encode the strings
        res=""
        for s in arr:
            res+=str(len(s))+'#'+s
        
        return res

    def decode(self, s):
        # write your logic to decode the string
        ans=[]
        i=0
        
        while i<len(s):
            j=i
            while s[j]!='#':
                j+=1
                
            length=int(s[i:j])
            
            ans.append(s[j+1:j+1+length])
            i=j+1+length
        
        return ans