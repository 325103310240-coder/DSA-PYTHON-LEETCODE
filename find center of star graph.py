class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        count=0
        x=[]
        for i in range(len(edges)-1):
            if edges[i][0]==edges[i+1][0] or edges[i][0]==edges[i+1][1]:
                x.append(edges[i][0])
            else:
                x.append(edges[i][1])
            if len(x)>=1:
                return x[0]
                break

            
        

        
    
        
        
