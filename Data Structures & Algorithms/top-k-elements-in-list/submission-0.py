class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """

        countMap = {} # This will count the occurences of each value

        '''
        The "frequency" array will be the same size as the input array
        (This is because in the worst case one number can only up show up a max of "len(nums)" amount of time)
        The index represents the count of a number and the value at that index will be an array of numbers that shows up "index" amount of times
        '''
        frequency = [[] for i in range(len(nums) + 1)] # This creates "len(nums) + 1" amount of sub-arrays within the "frequency" array

        for num in nums:
            countMap[num] = 1 + countMap.get(num, 0)
        
        for num, count in countMap.items(): # ".items()" returns every key value pair in countMap. "num" and "count" hold those values so that it's easy to work with
            frequency[count].append(num) # As stated above, we are making the index represent how many times a number shows up
        
        result = []

        for i in range(len(frequency) - 1, 0, -1): # This is where we start walking through the frequency list and look for our top k elements
            for n in frequency[i]: # Remember that each element of the "frequency" array is also an array, hence why we must iterate here as well
                result.append(n)
                if len(result) == k: # We are guaranteed that there will be a solution so we only have to worry about WHEN the length of "result" equals k, not IF it will
                    return result
        