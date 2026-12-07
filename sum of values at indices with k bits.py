class Solution(object):
    def sumIndicesWithKSetBits(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        sum=0
        for i in range(len(nums)):
            n=str(bin(i)[2:])
            count=0
            for j in range(len(n)):
                if n[j]=='1':
                    count+=1
            if k==count:
                sum=sum+nums[i]
        return sum

        
