class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # logic, if last element in path is (, we can choose ) or if budget > 0 we can choose (
        res = []
        

        def backtrack(path: str, budget: int, open_now: int):
            if budget == 0 and open_now == 0:
                res.append(path)

            # we have two options given path, budget and open_now
            # if budget allows, open one more
            # if opened allows, close one
            
            # Budget allow new opening
            if budget > 0:
                # we can choose '(', and open a new one
                path += '('
                backtrack(path, budget = budget-1, open_now = open_now + 1)
                path = path[:-1]        # backtracking
            # Open_now allow closing
            if open_now > 0:
                # we can add ')'
                path += ')'
                backtrack(path, budget = budget, open_now = open_now - 1)
                path = path[:-1]        # backtracking
            


        backtrack('(',budget = n - 1, open_now = 1)
        return res