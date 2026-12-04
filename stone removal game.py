class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        x=[]
        for j in range(10,0,-1):
            if n>=j:
                n=n-j
                x.append(j)
            else:
                break
        if len(x)%2==1:
            return True
        else:
            return False
        
