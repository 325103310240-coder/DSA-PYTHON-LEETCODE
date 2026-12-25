class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        x=[]
        for i in set(bulbs): 
            if (bulbs.count(i)<2):
                x.append(i)
            elif (((bulbs.count(i))%2)==1):
                x.append(i)
            elif (bulbs.count(i)%2==0):
                continue
        x.sort()
        return x


            
        
