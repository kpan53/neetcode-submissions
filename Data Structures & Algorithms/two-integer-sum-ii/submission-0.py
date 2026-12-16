class Solution:
    '''
    Note that 1-indexed basically means instead of starting from 0, it starts from 1
    Brute Force:
        Since we know that the array is sorted in increasing order, in a brute force method we wouldn't have to check any numbers after our current check
            exceeds the target
            Ex: [1, 3, 4, 5, 7, 10, 11], target = 9 ---> We'll start with the number 1
            1 + 3 = 3 ---> not the target so you keep checking ...
            eventually you reach ---> 1 + 10 = 11 ---> This is the first time within the checks that our result is greater than the target
                At this point, you can just stop checking since we know the rest of the numbers will be to large to reach "target"
                    (we know this because its guaranteed that the list is in increasing order (aka non-decreasing order))
    
    Two Pointer:
        Imagine the same array from above ---> [1, 3, 4, 5, 7, 10, 11], target = 9
        We will create a left pointer at the start, and the right pointer at the end
        The key to this algorithm is using the fact the last will always be in increasing order
        Lets start at 1 and 11 ---> 1 + 11 = 12 which is greater than the target
            We are now faced with two options. It's to either move the left pointer or the right pointer.
                Moving the left pointer ---> 3 + 11 = 14, this not only greater than the target, but also greater than the first sum of 12
                    which we don not want
                Moving the right pointer ---> 1 + 10 = 11, this is still greater than the target, but it is less than the first sum we had found
                    which is a step in the right direction
                You basically need to make these checks everytime to decide which is the correct pointer to move
                    If the sum of the pointers is too big, we have to decrement the right pointer
                    If the sum of the pointers is too small, we have to increment the left pointer
    '''
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            currentSum = numbers[left] + numbers[right]

            if currentSum > target:
                right -= 1
            
            elif currentSum < target:
                left += 1
            
            else:
                return ([left + 1, right + 1])
        