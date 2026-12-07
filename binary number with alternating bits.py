class Solution(object):
    def hasAlternatingBits(self, n):
        """
        :type n: int
        :rtype: bool
        """
        n=bin(n)[2:]
        n=str(n)
        for i in range(len(n)-1):
            j=i+1
            if n[i]==n[j]:
                return False
                break
        return True

        
