class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        used = [False] * len(nums)

        def backtrack():
            if len(path) == len(nums):
                result.append(path.copy())
                return

            for i in range(len(nums)):
                """
                1. How do you check whether nums[i] has already been used?
                2. If it hasn't been used, how do you add it to path?
                3. After adding it, what recursive call should you make?
                """
                if used[i]:
                    continue
                
                path.append(nums[i])
                used[i] = True

                backtrack()

                path.pop()
                used[i] = False

        backtrack()
        return result