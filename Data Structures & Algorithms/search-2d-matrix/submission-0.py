class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for val in matrix:
            if(val[-1] >= target):
                for i in val:
                    if(i ==  target):
                        return True
        return False
        