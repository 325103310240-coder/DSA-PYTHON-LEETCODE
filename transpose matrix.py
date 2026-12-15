class Solution(object):
    def transpose(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        trans=[]
        for i in range(0,len(matrix[0])):
            row=[]
            for j in range(0,len(matrix)):
                row.append(matrix[j][i])
            trans.append(row)
        return trans
        
