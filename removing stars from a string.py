class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """
        x=[]
        for i in range(len(s)):
            if s[i]=='*':
                x.pop()
            else:
                x.append(s[i])
        return "".join(x)

        
