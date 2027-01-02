class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsdict = {}

        for index, num in enumerate(nums):
            diff = target - num
            if diff in numsdict:
                return [numsdict[diff], index]
            
            numsdict[num] = index

        return []