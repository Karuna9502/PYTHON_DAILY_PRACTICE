class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        my_set = set(nums)
        longest = 0 
        
        for num in my_set:
            if num - 1 not in my_set:
                x = num
                count = 1 
                
                # Indent these lines inside the 'if' block
                while x + 1 in my_set:
                    x = x + 1 
                    count += 1 
                longest = max(longest, count)
                
        return longest
        # my_set = set()
        # longest = 0
        # for num in my_set: 
        #     my_set.add(nums[num])

        #     if num - 1 not in my_set:
        #         x = num 
        #         count = 1 
                 
        #         while num + 1 in my_set:
        #             x = x + 1 
        #             count = count + 1 
        #         longest = max(longest, max)
        # return longest 

        # n = len(nums)
        # my_set = set()
        # longest = 0

        # # for i in range(0,n):
        # #     my_set.add(nums[i])
         
        # for num in my_set:
        #     if num - 1 not in my_set:
        #         x = num
        #         count = 1 
        #     while x + 1 in my_set:
        #         x = x + 1 
        #         count += 1 
        #     longest = max(longest, count)
        # return longest

        # n = len(nums)
        # nums.sort()
        # last_smaller = float("-inf")
        # longest = 0 
        # for i in range(0,n):
        #     num = nums[i]
        #     if num - 1 == last_smaller:
        #         count += 1 
        #     elif num - 1 != last_smaller:
        #         count = 1 
        #         num = last_smaller 
        #     longest = max(longest, count)
        # return longest       
