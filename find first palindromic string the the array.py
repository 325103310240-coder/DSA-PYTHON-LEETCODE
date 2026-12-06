class Solution(object):
    def firstPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        for i in words:
            s=i
            if s==s[::-1]:
                return s
                break
            else:
                continue
        return ""
        
