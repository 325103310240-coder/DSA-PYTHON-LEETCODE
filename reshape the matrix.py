class Solution(object):
    def matrixReshape(self, mat, r, c):
        """
        :type mat: List[List[int]]
        :type r: int
        :type c: int
        :rtype: List[List[int]]
        """
        n=len(mat)
        m=len(mat[0])
        if n*m==r*c:

            import numpy as np
            reshaped=np.reshape(mat,(r,c))
            return reshaped.tolist()
        else:
            return mat
        
