class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
            A clever trick to avoid O(n^2) time complexity would be the following --->
            Initalize the HashMap as empty first
            Then check if the first difference is in the HashMap ---> No because rn it's empty
            We then add num into the HashMap with the num being the key and the index being the value
            Doing it this way avoids choosing the same index to meet the difference goal (not allowed here)
            Also note that when doing it this way, the target may be missed on the first iteration
            This is because we know that the value we need to add up to the target number is in the array,
                but our algorithm hasn't added it to the HashMap yet.
            This is not to worry about since when we reach the number in the array we will add it into the
                HashMap and the correct indicies will be found
            
            Why is this clever? ---> Because we know only have to iterate through the array once
                effectively cutting Time Complexity from O(n^2) to O(n)
        '''

        ''' Below was my attempt for this which I got stuck on 
        numsMap = {}
        for i in range(len(nums)):
            difference = target - nums[i]
            if numsMap.get(difference, -1) != -1: #We've found the difference
                return [numsMap.get(nums[i], -1), numsMap.get(difference, -1)]
            else:
                numsMap[nums[i]] = i
        '''
        prevMap = {}
        for i, n in enumerate(nums): # enumerate() gives us a 
            difference = target - n
            if difference in prevMap:
                return [prevMap[difference], i]
            else:
                prevMap[n] = i

        '''
        The below code was my own solution I created first, but the Time Complexity is O(n^2) which isn't good

        numsMap = {}    

        for i in range(len(nums)):
            numsMap[nums[i]] = i # HashMap has Key:Value ---> The Number:Index
        for i in range(len(nums)):
            difference = target - nums[i] # We now want to find this difference in the hashMap
            idxOne, idxTwo = numsMap.get(nums[i], -1), numsMap.get(difference, -1)
            if idxOne < idxTwo:
                return [idxOne, idxTwo]
            else:
                return [idxTwo, idxOne]
        '''


        