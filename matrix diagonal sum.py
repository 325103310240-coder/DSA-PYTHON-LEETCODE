class Solution(object):
    def diagonalSum(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: int
        """
        sum=0
        for i in range(0,len(mat)):
            sum=sum+mat[i][i]
        for i in range(0,len(mat)):
            mat[i].reverse()
        for i in range(0,len(mat)):
            sum=sum+mat[i][i]
        if len(mat)%2!=0:
            sum=sum-mat[(len(mat)-1)/2][(len(mat)-1)/2]
            return sum
        else:
            return sum
        

