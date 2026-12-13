class Solution:
    def houseRobber(self, money):
        if len(money) == 1:
            return money[0]
            
        def rob_linear(houses):
            prev2, prev1 = 0, 0
            for amount in houses:
                prev2, prev1 = prev1, max(prev1, prev2 + amount)
            return prev1
            
        return max(rob_linear(money[:-1]), rob_linear(money[1:]))
