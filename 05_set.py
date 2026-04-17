fruits = {"banana", "apple", "cherry"}
print(fruits)
fruits.add("cherry")
print(fruits)
fruits.add("pineapple")
print(fruits)
fruits1 = fruits
fruits1.update(["guaba", "avocado"])
print(fruits1)
fruits1.remove("cherry")
print(fruits1)
fruits1.remove("guaba")
print(fruits1)

set1 = set([0, 1, 2, 3, 4, 5])
set2 = set([4, 5, 6, 7, 8, 9, 10])
print(set1 & set2)  # 교집합
print(set1.intersection(set2))  # 교집합
print(set1 | set2)  # 합집합
print(set1.union(set2))  # 합집합
print(set1 - set2)  # 0~3
print(set2 - set2)  # 6~10

nums = 1, 2, 3  # packing
print(nums)
print(type(nums))
num1, num2, num3 = nums  # unpacking
print(num1, num2, num3)
# a1, a2, a3, a4 = nums # not enough values to unpack (expected 4, got 3)


numsa = [1, 2, 3, 4, 5]
numa1, numa2, numa3, numa4, numa5 = numsa  # list unpacking
print(numa1, numa2, numa3, numa4, numa5)
numa11, numa12, *numa13 = numsa
print(numa11, numa12, numa13)

numsb = (1, 2, 3)
numb1, numb2, _ = numsb
print(numb1, numb2)

student = {"name": "Kang", "major": "AI", "grade": "A"}
a, b, c = student
print(a, b, c)
set1 = {1, 2, 3, 4}
a, *b, c = set1
print(a, b, c)
