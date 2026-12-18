class Solution:
    targetMap = dict()

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if nums == []:
            return []

        solutions = []
        
        remaining = target - nums[0]

        if remaining in self.targetMap:
            res = targetMap[remaining]
            for r in res:
                r.append(nums[0])

            return res


        if remaining == 0:
            return [[nums[0]]] + self.combinationSum(nums[1:], target)
            

        if remaining < 0:
            return self.combinationSum(nums[1:], target)

        sols = self.combinationSum(nums[0:], remaining)
        for sol in sols:
            sol.append(nums[0])


        other_sols = self.combinationSum(nums[1:], target)
        return other_sols + sols