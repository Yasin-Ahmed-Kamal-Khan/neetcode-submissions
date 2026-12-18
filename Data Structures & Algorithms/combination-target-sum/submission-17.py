class Solution:

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        memo = dict()

        def dp(nums, target):
            if nums == []:
                return []

            solutions = []
            
            remaining = target - nums[0]

            if (len(nums), target) in memo:
                return memo[(len(nums), target)]

            if remaining == 0:
                memo[(len(nums), target)] = [[nums[0]]] + dp(nums[1:], target)
                return [[nums[0]]] + dp(nums[1:], target)
                

            if remaining < 0:
                return dp(nums[1:], target)

            sols = dp(nums[0:], remaining)
            new_sols = [[nums[0]] + sol for sol in sols]


            other_sols = dp(nums[1:], target)
            return other_sols + new_sols

        return dp(nums, target)