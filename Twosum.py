

def twoSum(nums, target):
    hasher = {}
    for i, idx in enumerate(nums):
        print(hasher)
        if target - idx in hasher:
            print('achou o certo')
            return [hasher[target - idx], i]
        hasher[idx] = i
            
nums = [3,4,5,2]
target = 8

resultado = twoSum(nums, target)