class Solution:
    '''
    Imagine that we have three pointers in the array
        If we set a as being a number, then working with the points b and c is the same as the Two Sum II problem right before this one
            We can use a left point and right pointer and check if the sum of the pointers is less than or greater than 0 and move the pointers accordingly
                Note that an important restriciton on the input array in Two Sum II was that the array was in increasing order
                    We will do the same here by sorting the array before we start working with the pointers
    Time Complexity: O(nlogn) + O(n^2) ---> O(n^2) <--- O(nlogn) to sort the array and O(n^2) to complete the two sum,
        since O(n^2) is greater than O(nlogn) we can just say that the time complexity is O(n^2)
    Space Complexity: Can be O(1) or O(n) depending on how the sorting is done (some libraries do take extra space to complete sorting)
    '''
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        for i, a in enumerate(nums): # This outer for loop ensures that each number in the array that can be an a pointer gets checked
            if i > 0 and a == nums[i - 1]: # Checks if we aren't working the first number and if the current num is the same as the one right before it
                continue # In this case we don't want to use this number as the a pointer because we've already used it before as an a pointer which would
                # lead to duplicate triplets being stored in result
            
            left, right = i + 1, len(nums) - 1 # This is the same idea as Two Sum
            while left < right:
                threeSum = a + nums[left] + nums[right]
                if threeSum > 0: # If the sum is to big we have to decrement the right pointer
                    right -= 1
                elif threeSum < 0: # If the sum is to small we have to increment the left pointer
                    left += 1
                else:
                    result.append([a, nums[left], nums[right]])
                    '''
                    How can we efficiently update these pointers?
                        Imagine that we are working with the two sum array [-2, -2, 0, 0, 2, 2]
                            "left" is at the start and "right" is at the end
                                we see that moving the "left" pointer also leads to -2, so we move it again to 0
                                our while loop would then check the sum of left + right and notice that the sum is too big which would automatically decrement "right"
                        So we really only need to update one of the pointers and our while loop will take care of the rest
                    '''
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        return result
        