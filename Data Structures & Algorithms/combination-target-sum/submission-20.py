class Solution:

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        memo = dict()

        def dp(i, target):
            if i == len(nums):
                return []

            solutions = []
            
            remaining = target - nums[i]

            if (i, target) in memo:
                return memo[(i, target)]

            if remaining == 0:
                memo[(i, target)] = [[nums[i]]] + dp(i+1, target)
                return [[nums[i]]] + dp(i+1, target)
                

            if remaining < 0:
                return dp(i+1, target)

            sols = dp(i, remaining)
            new_sols = [[nums[i]] + sol for sol in sols]
            other_sols = dp(i+1, target)

            memo[(i, target)] = new_sols + other_sols
            return other_sols + new_sols

        return dp(0, target)