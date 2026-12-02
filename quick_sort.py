def quick_sort_partition(nums, low, high):
    pivot = nums[low]
    i = low 
    j = high 
    while i < j:
        while nums[i] <= pivot and i <= high - 1 :
            i += 1 
        while nums[j] > pivot and j >= low + 1:
            j -= 1 
        if i < j :
            nums[i] , nums[j] = nums[j], nums[i]
    nums[low], nums[j] = nums[j], nums[low]
    return j 
def qucik_sort(nums, low, high):
    if low < high:
        p_index = quick_sort_partition(nums, low, high)
        qucik_sort(nums, low, p_index - 1 )
        qucik_sort(nums, p_index + 1, high)
nums = [2,3,4,1,4,0,6,7,5,4,24,3,54,6,22]
sorted_arry = qucik_sort(nums,0,len(nums)-1)
print(nums)  
