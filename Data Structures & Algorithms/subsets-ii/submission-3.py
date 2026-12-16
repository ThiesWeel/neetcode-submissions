class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()     # O(nlogn)
        n = len(nums)
        # a first solution would be to pass all using backtracking, 
        # saving all to a res set that we then save to a list
        self.res = set()
        def bt(path,i):
            # save path with which we called the func
            if i == n:
                # we considered all elements
                self.res.add(tuple(path))
                return
            else:
                # call with i added
                path.append(nums[i])
                bt(path,i+1)

                # backtrack
                path.pop()
                bt(path,i+1)

        bt([],0)
        return [list(item) for item in self.res]