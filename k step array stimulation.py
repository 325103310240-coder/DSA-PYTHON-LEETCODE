class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        while k>0:
            updated=nums[:]
            for i in range(len(nums)):
                if i>0 and nums[i]>nums[i-1]:
                    updated[i]+=1
                
                if i<len(nums)-1 and nums[i]<=nums[i+1]:
                    updated[i]-=1
            nums=updated
            
            k=k-1
                
        return nums
        
