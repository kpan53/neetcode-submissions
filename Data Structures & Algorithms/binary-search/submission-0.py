'''
Very common interview question

Note that the input array is sorted
We start at the half way mark and then check if the value is greater than or less than the value at the middle of the array
    We move to the left if the target is less than the value and right if its greater
        The key here is to recognize that if we can get rid of entire "halves" of the array once we perform the conditional check of less than or greater than
'''


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        leftP, rightP = 0, len(nums) - 1

        while leftP <= rightP: #We do a less than or equal to here because if leftP == rightP that means we haven't checked that value yet, so we wait for them to cross
            mid = (leftP + rightP) // 2
            if nums[mid] > target:
                rightP = mid - 1 # Moves the right pointer, originally at the end of the array, to the middle
            elif nums[mid] < target:
                leftP = mid + 1
            else:
                return mid
        
        return -1

            