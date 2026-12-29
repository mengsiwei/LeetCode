# Last updated: 12/29/2026, 2:26:22 PM
class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        num_set = set(nums)

        max_length = 0

        for num in num_set:
            if num - 1 not in num_set:
                length = 1

                while num + length in num_set:
                    length += 1
                
                max_length = max(max_length, length)
        
        return max_length

        