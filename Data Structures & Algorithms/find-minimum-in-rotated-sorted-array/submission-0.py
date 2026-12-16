'''
Binary Search will be used sliightly differently here
    If we know that nums is in sorted ascending order, we cna just return the value at the left pointer since we know that'd be the minimum
One method would be to find the "pivot" point in nums
    The numbers in nums will be in ascending order untill the pivot point is reached 
    (Ex: [3, 4, 5, 1 , 2]) 3 ---> 4 ---> 5 ---> 1, at this point we notice that the value is not in ascending order so we can just return the index that holds 1

Another method
    Think about the array as being in a left portion and right portion
        There will be a left portion of the array that is sorted and also a right portion of the array that is sorted
            This kind of comes back to the pivot point from earlier
                The left and right portions are indentified by knowing where the pivot is
        So if the mid pointer is currently in one portion, we want to move the pointer into the other portion (so either from left to right or vice versa)

        How can we figure these portions out?
            We know that one portion will be greater than the other portion (look at example from above still)
                In the first iteration the mid value is at 5, if we compare it to 3 we see that 5 is greater than 3
                    This must mean that the mid pointer currently is still part of the left sorted portion
                        So we checked if nums[mid] >= nums[left]
                    Once we identify that a portion is sorted (we do this by chacking if the left pointer is less than the right pointer)
                        We can just return the left pointer since we know that's the minimum value of that portion
                            We then compare this value with the value of the other sorted portion and then return the minimum value between the two
    
    So in a nutshell ---> We are finding the two sorted portions, returning the min values from both portions and then comparing those values to return the min of those    
'''


class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0] # This at the start can be whatever
        l , r = 0, len(nums) - 1

        while l <= r:
            if nums[l] < nums[r]: # This means we've entered a sorted portion of the array and should check if the min value of this portion is smaller than the current min
                res = min(res, nums[l])
                break # We can break because of the strucutre of the input arrays (the right portion always holds the smallest value)
            
            m = (l + r) // 2
            res = min(res, nums[m]) # Checks if the mid point is less than the current min
            if nums[m] >= nums[l]: # This means that the current midpoint is part of the left sorted portion
                l = m + 1 # So we move the mid pointer to the right portion by moving the left pointer
            else: # The current pointer is in the right portion
                r = m - 1
        
        return res
        