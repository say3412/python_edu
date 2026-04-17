# 내장 함수
max_value = max(10, 20, 50)
min_value = min(1, 3, 30)

max_str = max("acc", "abc", "aac")
min_str = min("acc", "abc", "aac")

print(max_value)
print(min_value)
print(max_str)
print(min_str)

result = eval("10+20+30+40")
print(result)
result1 = eval("not 40>50")
print(result1)

list1 = [2, 5, 5, 3, 9, 1]
result2 = sorted(list1)
print(result2)

str1 = "안녕하세요"
str_id = id(str1)
print(str_id)

list_id = id([1, 2, 3, 4, 5])
print(hex(list_id))
print(oct(list_id))

print(type(3.14))
print(type([1, 2, 3, 4, 5]))

print(abs(-5))

# 내장 모듈 : import 해서 사용한다
# import datetime
# import datetime as dt

# today = dt.date.today()
# print(today)

# now = dt.datetime.now()
# print(now)

# know = now + dt.timedelta(hours=9)
# print(know)

# time_diff = know - now
# print(time_diff)

from datetime import date, datetime

xmas1 = datetime(2026, 12, 25, 0, 0, 0)
print(xmas1)

xmas2 = date(2026, 12, 25)
print(xmas2)

import time

print(time.time())

local_time = time.localtime(time.time())
str_time = time.strftime("%Y-%m-%d %H:%M:%S", local_time)
print("str_time : ", str_time)

import random

print(random.random())
print(random.randrange(1, 7))
print(random.randint(1, 7))

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random.shuffle(list1)
print(list1)
print(random.choice(list1))
print(random.sample(list1, 3))  # list1에서 아무거나 3개

# quiz

# today = datetime.date.today()
# last_day = date(2026, 12, 31)
# left_days = last_day - today
# print(left_days)

nums = list(range(1, 46))
random.shuffle(nums)
lottos = nums[0:6]
print(lottos)

# 경로에 directory 만들기
# import os

# dir(os)

# print(os.sep)  # 경로구분자
# cur_dir = os.getcwd()
# print(cur_dir)
# test_dir = os.path.join(cur_dir, "test")
# print(test_dir)

# print(os.path.exists(test_dir))

# if not os.path.exists(test_dir):
#     os.mkdir(test_dir)
# print(os.path.exists(test_dir))


