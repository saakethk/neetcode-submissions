class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        starts: set[int] = set()
        unique_nums = set(nums)

        for num in nums:
            if num - 1 not in unique_nums:
                starts.add(num)

        highest_seq_len = 0
        for start in starts:
            
            seq_len = 0
            while start + seq_len in unique_nums:
                seq_len += 1

            if seq_len >= highest_seq_len:
                highest_seq_len = seq_len

        return highest_seq_len


        