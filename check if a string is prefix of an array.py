class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        found=True
        if len(s)<len(words[0]):
            return False
        else:
            x=""
            for i in range(len(words)):
                x+=words[i]
                if s==x:
                    found=True
                    break
        
                else:
                    found=False
                
        
        if found==True:
            return True
        else:
            return False
