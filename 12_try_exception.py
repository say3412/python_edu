str1 = input("피제수를 입력하세요")
str2 = input("제수를 입력하세요")

try:
    num1 = int(str1)
    num2 = int(str2)
    result = num1 // num2
    # print("{} / {} = {}".format(num1, num2, result))
except ValueError:
    print('숫자를 입력하세요.')
except ZeroDivisionError:
    print('0으로 나눌 수 없습니다.')
except Exception as e:
    print("입력값을 확인하세요.", e)
else:
    print("{} / {} = {}".format(num1, num2, result))
finally:
    print('종료하겠습니다.')

try:
    with open('test11.txt', 'r') as f:
        lines1 = f.readlines()
        for line in lines1:
            print(line)
except FileNotFoundError:
    print('파일을 여는 중 예외가 발생했습니다.')
except Exception as e:
    print('예외발생 :', e)


