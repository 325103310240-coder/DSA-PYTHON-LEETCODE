class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        y=set()
        i=0
        maxi=0
        for j in range(len(s)) :
            while s[j] in y:
                y.remove(s[i])
                i+=1
            y.add(s[j])
            maxi=max(maxi,j-i+1)
        return maxi

        

    
        
