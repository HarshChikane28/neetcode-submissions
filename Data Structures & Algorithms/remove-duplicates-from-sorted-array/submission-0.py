class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        nnums = []
        i = 0
        j = -1

        while i < len(nums):
            if not len(nnums):
                nnums.append(nums[i])
                j += 1

            elif nums[i] != nnums[j]:
                nnums.append(nums[i])
                j += 1

            i += 1

        nums[:len(nnums)] = nnums

        return len(nnums)