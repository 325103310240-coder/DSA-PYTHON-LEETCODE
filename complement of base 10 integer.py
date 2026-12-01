class Solution(object):
    def bitwiseComplement(self, n):
        """
        :type n: int
        :rtype: int
        """
        n=bin(n)[2:]
        n=str(n)
        a=""
        for i in range(0,len(n)):
            if n[i]=='1':
                a+='0'
            else:
                a+='1'
        a=int(a,2)
        return a
        
