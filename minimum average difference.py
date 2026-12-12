class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        x=[]

        n=len(nums)
        avg1=0
        avg2=0
        sum3=sum(nums)
        sum1=0
        n1=0
        for i in range(len(nums)):
            
            sum1=sum1+nums[i]
            n1=n1+1
            
            avg1=sum1//n1
            n3=n-n1
            
            if n3>0:
                sum2=sum3-sum1
            
                
                avg2=sum2//n3
            else:
                avg2=0
            x.append(abs(avg1-avg2))
        return x.index(min(x))
            


        
