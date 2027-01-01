from collections import defaultdict

class Solution:
    def distinctNumbers(self, nums: list[int], k: int) -> list[int]:
        counts = defaultdict(int)
        ans = []
        
        for i, num in enumerate(nums):
            counts[num] += 1
            
            if i >= k:
                left_num = nums[i - k]
                counts[left_num] -= 1
                if counts[left_num] == 0:
                    del counts[left_num]
                    
            if i >= k - 1:
                ans.append(len(counts))
                
        return ans
