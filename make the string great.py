class Solution(object):
    def makeGood(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=list(s)
        i=0
        while i<(len(s)-1):
            ab=s[i]
            bc=(chr(ord(s[i])-32))
            if bc==s[i+1] or chr(ord(s[i+1])-32)==s[i]:
                del s[i]
                del s[i]
                i=max(0,i-1)
            else:
                i+=1
        s="".join(s)
        return s
        
