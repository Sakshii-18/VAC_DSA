nums = [1,1,2,3,3,4,5,5,4]

res =0
for i in range(len(nums)):
    res = nums[i] ^ res
print(res)