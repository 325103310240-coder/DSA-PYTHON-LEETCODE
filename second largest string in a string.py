class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        x=[]
        for i in range(len(s)):
            if ('0'<=s[i]<='9') and s[i] not in x:
                x.append(s[i])
            else:
                continue
        x.sort(reverse=True)
        if len(x)>1:
            return int(x[1])
        else:
            return -1

        

        
