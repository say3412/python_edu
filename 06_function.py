def sayHello():
    print('Hello World!')
sayHello()

def hello(greeting, *names):
    for name in names:
        print(greeting, name)
        
hello('안녕', '진', '슈가', '제이홉', '지민', 'RM')

def fn(first, second, third):
    print(first)
    return first + second + third

print(fn(1, 2, 3))
print(fn(first=1, second=2, third=3))
print(fn(second=2, third=3, first=1))

def fn1(first=1, second=3, third=5):
    # return first + second + third
    return first, second, third

print(fn1())
print(fn1(1,2,3))
print(fn1(1,2))
print(fn1(1))
print(fn1(first=5))
print(fn1(second=5))
print(fn1(third=5))
print(fn1(first=1, third=3))

def fn1(first, second, third=5):
    # return first + second + third
    return first, second, third

print(fn1(1,2,3))
print(fn1(1,2))
print(fn1(second=1, first=3))

def fn2():
    return 1, 'hello', True

a,b,c = fn2() # unpacking 되서 할당
print(a,b,c)
a = fn2() # 튜플로 전체 할당
print(a)

# 리스트 반환시 unpacking
def ret_list():
   return [1,2]
li = ret_list()
print(li)
n1, n2 = ret_list()
print(n1, n2)
n1, _ = ret_list()
print(n1)

# quiz - 2개의 정수를 매개변수로 전달받아 몫과 나머지를 튜플로 반환하는 함수를 만드시오
def divide(num1, num2):
    return num1 // num2, num1 % num2

print(divide(15, 4))
a, b = divide(25, 6)
print(a, b)

