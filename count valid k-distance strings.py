class Solution(object):
    def countValidStrings(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        a=n-k

        count=(26**k)*(25**a)
        return count % ((10**9) +7)



            

