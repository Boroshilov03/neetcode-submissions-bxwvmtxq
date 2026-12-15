
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start):
            # Save the current subset
            result.append(path.copy())

            for i in range(start, len(nums)):
                # Choose
                path.append(nums[i])

                # Explore
                backtrack(i + 1)

                # Undo our choice
                path.pop()

        backtrack(0)
        return result
