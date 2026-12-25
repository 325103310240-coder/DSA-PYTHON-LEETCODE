class Solution(object):
    def assignUmbrella(self, rain):
        """
        :type rain: List[int]
        :rtype: List[str]
        """
        x=[]
        alice=0
        bob=0
        for i in range(len(rain)):
            if i==len(rain)-1 and rain[i]==1:
                x.append("Bob")
            elif i==len(rain)-1 and rain[i]==0:
                x.append("None")
                
            elif (rain[i]==1 and rain[i+1]==1) and alice<=bob:
                alice+=1
                x.append("Alice")
            elif (rain[i]==1 and rain[i+1]==1) and bob<alice:
                x.append("Bob")
                bob+=1
            elif (rain[i]==1 and rain[i+1]==0):
                x.append("Bob")
                bob+=1
            else:
                x.append("None")
        return x

        
