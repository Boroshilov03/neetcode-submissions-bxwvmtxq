
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start, current_sum):

            # 1. What if we reach target?
            if current_sum == target:
                result.append(path.copy())
                return
            # 2. What if we exceed target?
            if current_sum > target:
                return

            for i in range(start, len(nums)):

                # 3. Add current number to path
                path.append(nums[i])
                # 4. Make recursive call
                backtrack(i, current_sum + nums[i])
                # 5. Undo our choice
                path.pop()

        backtrack(0, 0)
        return result
