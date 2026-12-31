class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        friend=list(range(1,n+1))
        index=0
        while len(friend)>1:
            index=(index+k-1)%len(friend)
            friend.pop(index)
        return friend[0]