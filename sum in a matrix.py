class Solution(object):
    def matrixSum(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: int
        """
        x=[]
        y=[]
        for i in range(len(nums[0])):
            for j in range(len(nums)):
                a=max(nums[j])
                x.append(max(nums[j]))
                nums[j].remove(a)
            
            
        
            y.append(max(x))
            x=[]
        return sum(y)

        
