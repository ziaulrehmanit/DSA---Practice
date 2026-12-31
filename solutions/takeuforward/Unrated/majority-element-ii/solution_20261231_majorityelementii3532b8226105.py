class Solution:
    def majorityElementTwo(self, nums):
        num1, num2 = None, None
        count1, count2 = 0, 0

        for num in nums:

            if num == num1:
                count1 += 1
            elif num == num2:
                count2 += 1
            elif count1 == 0:
                num1 = num
                count1 = 1
            elif count2 == 0:
                num2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        res = []
        if nums.count(num1) > len(nums) // 3:
            res.append(num1)
        if num1 != num2 and nums.count(num2) > len(nums) // 3:
            res.append(num2)

        return res
