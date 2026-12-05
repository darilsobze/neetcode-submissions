class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l_row=0
        r_row=len(matrix)-1
        while(l_row <= r_row):
            mid_row = (l_row + r_row)//2
            if target >= matrix[mid_row][0] and target <=matrix[mid_row][-1]:
                l=0
                r=len(matrix[mid_row])-1
                while l<=r:
                    mid=(l+r)//2
                    if matrix[mid_row][mid] == target:
                        return True
                    elif matrix[mid_row][mid] < target:
                        l=mid+1
                    else:
                        r=mid-1
                return False
                    
            elif target < matrix[mid_row][0]:
                r_row = mid_row-1
            else:
                l_row= mid_row+1
        return False

