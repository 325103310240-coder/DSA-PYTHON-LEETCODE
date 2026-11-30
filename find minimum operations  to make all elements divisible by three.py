class Solution(object):
    def minimumOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        for i in range(0,len(nums)):
            if nums[i]%3==0:
                continue
            else:
                if((nums[i]+1)%3==0):
                    count+=1
                elif((nums[i]-1)%3==0):
                    count+=1
                else:
                    count+=0
        return count

        
