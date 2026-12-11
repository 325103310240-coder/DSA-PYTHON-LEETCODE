class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        x=[]
        for i in range(len(accounts)):
            sum=0
            for j in range(len(accounts[i])):
                sum=sum+accounts[i][j]
            x.append(sum)
        return max(x)
            
        
