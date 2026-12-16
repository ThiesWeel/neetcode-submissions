class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def bt(path, start):
            # Every node in this tree is a valid subset
            res.append(path.copy())

            for i in range(start, len(nums)):
                # Skip duplicate choices at the same tree level
                if i > start and nums[i] == nums[i - 1]:
                    continue

                path.append(nums[i])
                bt(path, i + 1)
                path.pop()

        bt([], 0)
        return res
