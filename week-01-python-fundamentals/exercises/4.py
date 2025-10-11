#Given an array of ints, return True if the sequence of numbers 1, 2, 3 appears in the array somewhere.
# array123([1, 1, 2, 3, 1]) → True
# array123([1, 1, 2, 4, 1]) → False
# array123([1, 1, 2, 1, 2, 3]) → True

def array123(nums):
    i=0
    l=len(nums)
    count = False
    while i<l:
        if l>2 and i >= 1 and nums[i] == 2:
            count = nums[i-1] == 1 and nums[i+1] == 3
        i+=1
    return count

x = array123([1,1,2,3])
print(x)