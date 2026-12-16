class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        x=[]
        y=[]
        for i in nums:
            if i%2==0:
                x.append(i)
            else:
                y.append(i)
        for i in y:
            x.append(i)
        return x
        
