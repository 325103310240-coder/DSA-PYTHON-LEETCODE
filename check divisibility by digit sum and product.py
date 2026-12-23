class Solution(object):
    def checkDivisibility(self, n):
        """
        :type n: int
        :rtype: bool
        """
        m=list(str(n))
        sum1=0
        mul1=1
        for i in m:
            sum1=sum1+int(i)
            mul1=mul1*int(i)
        if n%(sum1+mul1)==0:
            return True
        else:
            return False

        
