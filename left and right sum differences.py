class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        leftsum=[0]*n
        sum1=sum(nums)
        rightsum=[0]*n
        sum2=0
        arr=[0]*n
        
        for i in range(1,n):
            sum2=sum2+nums[i-1]
            leftsum[i]=sum2
        for j in range(0,n-1):
            sum1=sum1-nums[j]
            rightsum[j]=sum1
        for i in range(0,n):
            arr[i]=abs(leftsum[i]-rightsum[i])
        return arr


        
