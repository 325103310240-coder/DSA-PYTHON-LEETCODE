class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        n=format(n,'032b')
        b=n[::-1]
        b=int(b,2)
        return b
        
