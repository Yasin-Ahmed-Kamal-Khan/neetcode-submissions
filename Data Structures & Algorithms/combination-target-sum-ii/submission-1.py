class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates = sorted(candidates)
        
        memo = dict()

        def helper(index: int, target: int) -> List[List[int]]:
            if (index, target) in memo:
                return memo[(index, target)]

            if index == len(candidates):
                memo[(index, target)] = []
                return []

            remaining = target - candidates[index]

            if remaining == 0:
                i = index + 1
                while i != len(candidates):
                    if candidates[i] != candidates[index]:
                        memo[(index, target)] = [[candidates[index]]] + helper(i, target)
                        return memo[(index, target)]
                    i += 1

                return [[candidates[index]]]

            continued = []
            for target_sum in helper(index + 1, remaining):
                continued.append(target_sum + [candidates[index]])

            intermediaries = []
            i = index + 1
            while i != len(candidates):
                if candidates[i] != candidates[index]:
                    intermediaries = helper(i, target)
                    break
                i += 1

            memo[(index, target)] = continued + intermediaries
            return memo[(index, target)]


        return helper(0, target)