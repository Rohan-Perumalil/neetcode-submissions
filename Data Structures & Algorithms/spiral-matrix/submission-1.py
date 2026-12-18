class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []

        while matrix and matrix[0]:

            res.extend(matrix.pop(0))

            for row in matrix:
                res.append(row.pop())
            
            if matrix:
                res.extend(reversed(matrix.pop()))
            
            for row in reversed(matrix):
                if row:
                    res.append(row.pop(0))
        
        return res