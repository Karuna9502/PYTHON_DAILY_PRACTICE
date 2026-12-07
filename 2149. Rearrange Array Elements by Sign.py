# def rearrange(nums):
#   pos = []
#   neg = []
#   for i in range(0, len(nums)):
#     if nums[i] > 0:
#       pos.append(nums[i])
#     else:
#       neg.append(nums[i])
#   # Step 2: Unindented loop to place them at even and odd indexes
#   for j in range(0, len(pos)):
#     nums[2 * j] = pos[j]
#     nums[(2 * j) + 1] = neg[j]
#   return nums
# nums = [5, 10, -3, -1, -10, 6]  
# print(rearrange(nums))


def rearrange(nums):
    n = len(nums)
    result =[0] * n 
    pos_index = 0
    neg_index = 1 
    for i in range(0,n):
        if nums[i] >= 0:
            result[pos_index] = nums[i]
            pos_index += 2 
        else:
            result[neg_index] = nums[i]
            neg_index += 2 
    return result

nums = [5,10,-3,-1,-10,6]
print(rearrange(nums))
