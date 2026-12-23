class Solution(object):
    def checkPrimeFrequency(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        x=[]
        y=[]
        z=[]
        for i in set(nums):
            x.append(nums.count(i))
        

        for i in x:
            count=0
            if i<2:
                z.append(i)
            elif i==2:
                y.append(i)
            else:

                for j in range(2,i):
                    if i%j==0:
                        count+=1
                    else:
                        continue
                if(count==0):
                    y.append(i)
                else:
                    z.append(i)
        if len(y)==0:
            return False
        else:
            return True

                


        
