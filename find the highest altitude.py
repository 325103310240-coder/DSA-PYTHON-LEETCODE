class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        n=len(gain)
        nums=[0]*(n+1)
    
        for i in range(1,n+1):
            nums[i]=nums[i-1]+gain[i-1]
        return max(nums)
        
