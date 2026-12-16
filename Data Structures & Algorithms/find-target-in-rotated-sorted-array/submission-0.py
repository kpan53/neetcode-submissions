'''
A lot of this logic extends from the previous problem about finding the min in a rotated sorted array
    We seperate the array into a left and right portion
        Depending on the value of target we figure out which portion we need to be moving the mid value to
            This time we check both the left most and right most pointers to figure out which portion target would be in
'''


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0 , len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if target == nums[m]:
                return m
            # We first check if we are in the left portion
            if nums[l] <= nums[m]:
                '''
                elif target < nums[l]: # So if target is less than the mid value but also less than smallest value in the current portion
                    l = m + 1 # Since this evaluates to the same as target > nums[mid], we just attach an or statement
                '''
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                else:
                    r = m - 1
            # Now we check if we are in the right sorted portion of the array
            else:
                if target < nums[m] or  target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
        
        return -1
            



        