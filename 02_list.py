score = [10, 20, 30, 40, 50, 60]
print(score[0])  # 10
print(score[5])  # 60
print(score[1])  # 20
print(score[-1])  # 60
print(score[-3])  # 40

score[1] = 100
print(score[1])  # 100
# print(score[30]) # out of lange

# score[200] = 100 # list index out of range

score.append(99)
score.append("Hello")

score.insert(1, 11)
score.insert(2, "world")
print(score)

list1 = [1, 2, 3, 4, 5]
list2 = [5, 6, 7, 8, 9, 10]

print(list1 + list2)
print(list2 + list1)
print(list1 + list1)
print(list1 * 3)
print(list2 * 2)

# print('이름은 %s 나이는 %d'%(name, age))
# print('이름은 %s 나이는 %5d'%(name, age))
# print('이름은 %s 나이는 %05d'%(name, age))
# print('pi = %f'%3.141592)
# print('pi = %5.2f'%3.141592)
# print('pi = %.2f'%3.141592)
name = "Sarah"
age = 20
print("이름은 %s 나이는 %d" % (name, age))
print("이름은 %s 나이는 %5d" % (name, age))
print("이름은 %s 나이는 %05d" % (name, age))
print("my name is %s and my age is %05d" % (name, age))
print("my name is %s and my age is %05d" % ("Hana", 10))
# print('my name is %s and my age is %05d'%('Hana', '10')) # %d format: a real number is required

print("numbers check!! %f" % 3.141592)
print("numbers check!! %5.2f" % 3.141592)

length = len(score)
print("score length is {}".format(length))

bts = ["jin", "sugar", "jh", "rm", "jimin", "vue", "jk"]
print("bts members are all {}".format(len(bts)))

numbers = [1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

numbers1 = numbers[0:4]
print(numbers1)

print(numbers[:4])  # ~30
print(numbers[5:7])  # 50~60
print(numbers[7:])  # 70~
print(numbers[:])

r0 = range(10)  # 0~10
r1 = range(1, 10, 1)  # 1~10
r2 = range(10, 20, 2)  # 10~20 2jump
r3 = range(10, 1)

print(r0)
print(r1)
print(r2)
print(r3)

r4 = range(10, 0, -1)
r5 = range(10, 0, -2)
print(r4)
print(r5)

list1 = list(range(10))
list2 = list(range(1, 10))
list3 = list(range(1, 10, 2))
list4 = list(range(10, 0, -1))

print(list1)  # 0~9
print(list2)  # 1~9
print(list3)  # 1,3,5,7,9
print(list4)  # 10,9,8,7,6,5,4,3,2,1

student = ("jk", "ai", 3, 175, 4.5, True)
print(student)
print(student[0])
# student[0] = 'kk'
car = ("tesla", "model3", "red", 500)
print(car)

range1 = range(10)
tuple1 = tuple(range1)
print(tuple1)

range2 = range(-5, 15, 2)
print(tuple(range2))

# input
uage = input("how old are you?")
print(uage)
num = 3
diff = input("enter the diff")
# print(num + diff) # 'int' and 'str'
print(num + int(diff))
