class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        ans = []
        nums.sort()
        for i in range(0,n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i+1, n):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                k = j + 1
                l = n - 1 
                while k < l:
                    total = nums[i] + nums[j] + nums[k] + nums[l]
                    if total == target:
                        ans.append([nums[i], nums[j], nums[k], nums[l]])
                        k += 1 
                        l -= 1 
                        while k < 1 and nums[k] == nums[k - 1]:
                            k += 1 
                        while l > k and nums[l] == nums[l + 1]:
                            l -= 1 
                    elif total < target:
                        k += 1 
                    else:
                        l -= 1
        return ans
------------------------------------------------------------------------------------------
def foursum(arr):
    n = len(arr)
    if n < 4:
        return []
    my_set = set()
    for i in range(0,n):
        for j in range(i+1,n):
            for k in range(j+1,n):  
                for l in range(k+1,n):
                    total = arr[i] + arr[j] + arr[k] + arr[l]
                    if total == 0:
                        temp = [arr[i],arr[j],arr[k],arr[l]]
                        temp.sort()
                        my_set.add(tuple(temp))
    result =  []
    for ans in my_set:
        result.append(list(ans))
    return result
nums =  [1,0,-2,0,-2,2,5,9]
print(foursum(nums))
---------------------------------------------------------------------------------
def foursum1(arr, target=0):
    n = len(arr)
    my_set = set()
    for i in range(0, n):
        for j in range(i + 1, n):
            hash_set = set()
            for k in range(j + 1, n):
                fourth = target - (arr[i] + arr[j] + arr[k])
                if fourth in hash_set:
                    temp = [arr[i], arr[j], arr[k], fourth]
                    temp.sort()
                    my_set.add(tuple(temp))
                hash_set.add(arr[k])
    result = []
    for ans in my_set:
        result.append(list(ans))
    return result
nums = [1, 0, -2, 0, -2, 2, 5, 9]
print(foursum1(nums))  
