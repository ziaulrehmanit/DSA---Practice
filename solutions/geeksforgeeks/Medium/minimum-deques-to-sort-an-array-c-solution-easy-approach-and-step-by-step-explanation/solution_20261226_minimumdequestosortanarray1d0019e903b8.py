class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        sorted_indexes = sorted(range(n), key = lambda i: arr[i])
        
        dq = i = 0
        while i < n:
            dq += 1
            
            while i+1 < n and sorted_indexes[i] > sorted_indexes[i + 1]:
                i += 1
                
            while i+1 < n and sorted_indexes[i] < sorted_indexes[i + 1]:
                i += 1
                
            i += 1
        
        return dq
