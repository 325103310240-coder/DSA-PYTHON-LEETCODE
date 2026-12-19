class Solution(object):
    def heightChecker(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        expected=[]
        for i in heights:
            expected.append(i)
        expected.sort()
        count=0
        for i in range(len(heights)):
            if expected[i]!=heights[i]:
                count+=1
        return count
        
