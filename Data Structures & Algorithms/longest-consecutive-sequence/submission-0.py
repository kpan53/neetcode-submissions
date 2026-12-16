class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        We can identify a start of a consecutive sequence by checking if the current num has a "left neighbor"
        Ex: If the current number was 3, we would check if the number 2 is within the array (aka it's left neighbor)
            If the left neighbor is within the array (note that we turn the array into a HashSet to make checking for neighbors easier)
                then we know the current number is not the start of a sequence and we can continue
            If the left neighbor is not within the array, we know that the current number is the start of a sequence
        '''
        numSet = set(nums)
        longest = 0

        for num in nums:
            #Check if the num is the start of a sequence
            if (num - 1) not in numSet:
                length = 0
                while (num + length) in numSet: # At first length is equal to 0, so this would check the current number
                    length += 1 # Once we add one and go back to the conditional, the length is one greater and hance checking the next number
                longest = max(length, longest)
        
        return longest

        