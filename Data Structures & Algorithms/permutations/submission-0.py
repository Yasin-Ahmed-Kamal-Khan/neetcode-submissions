class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return []
        if len(nums) == 1:
            return [[nums[0]]]

        last = [[nums[0]]]
        for num in nums[1:]:
            new_last = []
            for perm in last:
                copy = perm.copy()
                new_res = []
                for space in range(len(copy) + 1):
                    copy_copy = copy.copy()
                    # print(copy_copy)
                    copy_copy.insert(space, num)
                    # print(copy_copy)
                    new_last.append(copy_copy)

            last = new_last

        return new_last
