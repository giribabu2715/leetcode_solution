class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        low=0
        high=2
        f={}
        count=0
        if len(s)<3:
            return 0
        for i in range(3):
            if s[i] not in f:
                f[s[i]]=1
            else:
                f[s[i]]+=1
        if len(f)==(high-low)+1:
            count+=1
        while(high<len(s)):
            high+=1
            low+=1
            if high==len(s):
                break
            f[s[low-1]]-=1
            if f[s[low-1]]==0:
                del f[s[low-1]]
            if s[high] not in f:
                f[s[high]]=1
            else:
                f[s[high]]+=1
            if len(f)==(high-low)+1:
                count+=1
        return count
            
           
            

