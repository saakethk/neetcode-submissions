class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique_elems = set()
        for num in nums:
            if num in unique_elems:
                return True
            unique_elems.add(num)
        return False
        