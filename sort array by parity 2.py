class Solution(object):
    def sortArrayByParityII(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        x=[]
        y=[]
        a=[]
        for i in nums:
            if i%2==0:
                x.append(i)
            else:
                y.append(i)
        for i in range(len(nums)):
            if i%2==0:
                a.append(x.pop())
            else:
                a.append(y.pop())
        return a

            
        
