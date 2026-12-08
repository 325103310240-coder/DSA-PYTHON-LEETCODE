class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        x=[]
        for i in range(0,len(operations)):
            if(operations[i]=='C'):
                x.pop()
            
            elif(operations[i]=='D'):

                x.append((x[-1]*2))
            
            elif(operations[i]=='+'):
                x.append(x[-1]+x[-2])
            
            else:
                x.append(int(operations[i]))
            
        return sum(x)
        
