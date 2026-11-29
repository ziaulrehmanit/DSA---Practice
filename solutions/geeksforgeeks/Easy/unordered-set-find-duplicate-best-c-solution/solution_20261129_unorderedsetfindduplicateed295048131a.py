from collections import Counter
class Solution:
    def findDuplicates(self, arr: list[int]) -> list[int]:
        
        freq = Counter(arr)
        duplicates = list(num for num, cnt in freq.items() if cnt > 1)
        return duplicates if duplicates else [-1]
