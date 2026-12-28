class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i = 0

        for num in nums2:
            while i < m and nums1[i] <= num:
                i += 1

            nums1.insert(i, num)
            nums1.pop()

            i += 1
            m += 1