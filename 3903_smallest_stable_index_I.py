def small_idx(nums,k):

    for i in range(len(nums)):
                max=nums[i]
                min=nums[i]
                for j in range(i+1):
                    if max<nums[j]:
                        max=nums[j]
            
            
                for j in range(i,len(nums)):
                    if min>nums[j]:
                        min=nums[j]
            
                if max-min<=k:
                    return i
                    
    return -1

print(small_idx([2,4,6,0,1],1))
