class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        x=[]
        for i in range(len(s)):
            if (s[i] in ['a','e','i','o','u']):
                x.append(1)
            else:
                x.append(0)
        count=sum(x[:k])
        maxcount=count

        n=len(s)
        for i in range(k,n):
            count=count-x[i-k]+x[i]
            

            maxcount=max(count,maxcount)
        return maxcount
        
            
