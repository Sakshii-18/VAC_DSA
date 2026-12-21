nums = [ 0,2,3]

for i in range(len(nums)):
            if (i & nums[i]):
                i=i+1
print(i)
                