class Solution(object):
    def findTheArrayConcVal(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        con=0
        x=[]
        if len(nums)%2==0:
            mid=len(nums)/2
            for i in range(0,mid):
                j=len(nums)-i-1
                x.append(str(nums[i]))
                x.append(str(nums[j]))
                y="".join(x)
                x=[]
                con=con+int(y)
        else:
            mid=len(nums)/2
            for i in range(0,mid):
                j=len(nums)-i-1
                x.append(str(nums[i]))
                x.append(str(nums[j]))
                y="".join(x)
                x=[]
                con=con+int(y)
            con=con+nums[mid//2]

            
            
        return con

        
