class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if nums == []:
            return []

        targetMap = dict()
        solutions = []
        
        remaining = target - nums[0]
        if remaining == 0:
            return [[nums[0]]] + self.combinationSum(nums[1:], target)
            

        if remaining < 0:
            return self.combinationSum(nums[1:], target)

        sols = self.combinationSum(nums[0:], remaining)
        for sol in sols:
            sol.append(nums[0])


        other_sols = self.combinationSum(nums[1:], target)
        return other_sols + sols