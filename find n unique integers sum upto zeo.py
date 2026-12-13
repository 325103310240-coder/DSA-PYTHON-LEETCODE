class Solution(object):
    def sumZero(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        x=[]
        if n%2!=0:
            for i in range(1,((n-1)//2)+1):
                x.append(i)
                x.append((-i))
            x.append(0)
            return x
        
        else:
            for i in range(1,(n//2)+1):
                x.append(i)
                x.append(-i)
            return x

            

        
