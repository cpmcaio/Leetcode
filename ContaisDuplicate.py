nums = [1,2,3,4]

def containsDuplicate(nums):
    hasher = {}
    for idx, i in enumerate(nums):
        if i in hasher:
            return True
        hasher[i] = idx
    return False

resultado = containsDuplicate(nums)
print(resultado)