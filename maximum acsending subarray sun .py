class Solution(object):
    def maxAscendingSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxsum=0
        
        for i in range(len(nums)):
            sum=0
            for j in range(i,len(nums)):
                if j==len(nums)-1:
                    sum=sum+nums[j]
            
                elif nums[j]<nums[j+1]:
                    sum=sum+nums[j]
                else:
                    sum=sum+nums[j]
                    break
            maxsum=max(sum,maxsum)
        return maxsum


        
