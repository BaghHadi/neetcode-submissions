class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        begin = 0
        end = len(matrix)-1
        while begin <= end :
            middle = begin + (end- begin)//2
            if target == matrix[middle][0] :
                return True
            elif target > matrix[middle][0] :
                begin = middle +1
            else :
                end = middle -1
        if end < 0:
            return False
        Ligne = matrix[end]

        begin = 0
        end = len(Ligne) - 1

        while begin <= end:
            middle = begin + (end - begin) // 2 
            current = Ligne[middle]

            if current == target:
                return True
            elif current < target:
                begin = middle + 1
            else:
                end = middle - 1

        return False
