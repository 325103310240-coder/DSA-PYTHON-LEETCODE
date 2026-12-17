class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=list(s)
        for i in range(0,len(s)):
            if i%2!=0:
                s[i]=chr(ord(s[i-1])+int(s[i]))
            else:
                continue
        return "".join(s)

        
