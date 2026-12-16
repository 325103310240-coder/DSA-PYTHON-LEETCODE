class Solution(object):
    def arrayRankTransform(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
    
        a=[]
        nums=sorted(set(arr))


        x={}
        for i in range(len(nums)):
            x[nums[i]]=i+1
        for i in arr:
            a.append(x[i])
        return a

    
        
        
