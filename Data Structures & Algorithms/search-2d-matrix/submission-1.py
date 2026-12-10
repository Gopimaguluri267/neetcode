class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binary_search(arr, target):
            n = len(arr)
            l = 0
            r = n-1

            while l<=r:
                m = l + ((r-l)//2)

                if target == arr[m]:
                    return True
                
                elif target < arr[m]:
                    r = m-1
                
                else:
                    l = m+1
            
            return False
        
        n_mat = len(matrix)
        l_mat = 0
        r_mat = n_mat-1

        while l_mat <= r_mat:
            m_mat = l_mat + ((r_mat-l_mat)//2)

            if matrix[m_mat][0] <= target <= matrix[m_mat][-1]:
                return binary_search(matrix[m_mat], target)
            
            else:
                if target < matrix[m_mat][0]:
                    r_mat = m_mat-1
                else:
                    l_mat = m_mat+1
        
        return False
