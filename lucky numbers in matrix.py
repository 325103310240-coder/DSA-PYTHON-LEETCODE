class Solution(object):
    def luckyNumbers(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        x=[]
        m=len(matrix)
        y=[]
        
        for i in range(0,m):
            min=matrix[i][0]
            n=len(matrix[i])
            for j in range(0,n):
                if matrix[i][j]<min:
                    min=matrix[i][j]
            x.append(min)
            
        for k in range(0,len(matrix[0])):
            max=matrix[0][k]
            n=len(matrix)
            for j in range(0,n):
                if matrix[j][k]>max:
                    max=matrix[j][k]
            y.append(max)
        found=0
        for i in x:
            for j in y:
                if i==j:
                    return [i]
                    found=1
                    break
            
        return []
    

        
        
                

            
            
                
        
