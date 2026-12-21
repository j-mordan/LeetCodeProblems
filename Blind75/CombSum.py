class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates = sorted(candidates)
        
        def find_comb(cand, target, curr, comb):
            if not cand:
                return
            elif target == 0:
                comb.append(curr.copy())
                return
            elif cand[0] > target:
                return
            else:
                curr.append(cand[0])
                find_comb(cand, target - cand[0], curr, comb)
                curr.pop()
                find_comb(cand[1:], target, curr, comb)
        comb = []
        find_comb(candidates, target, [], comb)
        return comb

#notes: I didn't realize that you could use variables from before a function in the function. I should use this instead of passing variables in for the future.
#mastery of concepts: 5/10