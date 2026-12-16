class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        trick = set()
        for num in nums:
            if num in trick:
                return True
            else:
                trick.add(num)
        return False
        