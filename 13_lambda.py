def add(a, b):
    return a + b


f = lambda a, b: a + b

print(add(1, 2))
print(f(1, 2))

f1 = lambda a, b: a + b if a % 3 == 0 else 0
print(f1(3, 1))
print(f1(4, 1))

alist = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def pow(x):
    return x**2


f2 = lambda x: x**2

print(map(pow, alist))
print(map(f2, alist))
print(map(lambda x: x**2, alist))
print(list(map(pow, alist)))
print(list(map(f2, alist)))
print(list(map(lambda x: x**2, alist)))

nums1 = [1, 2, 3, 4, 5]
nums2 = [6, 7, 8, 9, 10]

print(list(map(lambda x, y: x * y, nums1, nums2)))

# quiz
listb = list(range(1, 11))
print(list(map(lambda a: a * 5, listb)))

ages = [18, 30, 20, 5, 15, 17]


def check_adult(age):
    if age >= 19:
        return True
    else:
        return False


for age in filter(check_adult, ages):
    print(age)

for age in filter(lambda age: age >= 19, ages):
    print(age)

listc = list(range(1, 11))
result = list(map(lambda a: a**2, (filter(lambda num: num % 2 == 0, listc))))
print(result)

from functools import reduce

nums = [1, 2, 3, 4]

sum = reduce(lambda x, y: x + y, nums)
print(sum)

multi = reduce(lambda x, y: x * y, nums)
print(multi)

listd = list(range(1, 11))
rr = reduce(lambda a, b: a * b, filter(lambda a: a % 2 == 0, listd))
print(rr)

list1 = list(range(1, 10))
list2 = list(map(lambda x: x**2, list1))
print(list2)

list3 = [x**2 for x in list1]
list4 = [x**2 for x in range(1, 10)]
print(list3)
print(list4)

list5 = [x**2 for x in list1 if x > 5]
print(list5)

# quiz
# 축약표현으로 다음의 리스트를 만드시오.
# 1. 1~10까지 숫자의 제곱을 포함하는 리스트
# 2. 1~20까지의 짝수를 포함하는 리스트
# 3. 1~20까지의 숫자중 3의 배수를 포함하는 리스트
# 4. 1~20까지의 숫자중 5의 배수의 제곱을 포함하는 리스트
list6 = [x**2 for x in range(1, 10) if x % 2 == 0]
print(list6)

list7 = [x**2 for x in range(1, 11)]
print(list7)

list8 = [x for x in range(1, 21) if x % 2 == 0]
print(list8)

list9 = [x for x in range(1, 21) if x % 3 == 0]
list10 = [x**2 for x in range(1, 21) if x % 5 == 0]
print(list9)
print(list10)

# quiz
# 1부터 10 사이의 정수를 가진 리스트에서 짝수만 나오게 필터링한 결과 리스트의 모든 원소의 곱을 구하는 코드를 lambda, filter, reduce 함수를 사용해서 작성하시요.
liste = list(range(1, 11))
list11 = [x for x in range(1, 11) if x % 2 == 0]
list12 = reduce(lambda x, y: x * y, list11)
print(list12)

list13 = reduce(lambda x, y: x * y, filter(lambda x: x % 2 == 0, range(1, 11)))
print(list13)

list14 = reduce(lambda x, y: x * y, filter(lambda a: a % 2 == 0, range(1, 11)))
print(list14)
