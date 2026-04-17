dic1 = {}
dic2 = dict()
dic3 = {"name": "nana", 1: 30, False: [1, 2, 3]}
dict4 = dict(name="baba", height=180, age=18)

print(dic1)
print(dic2)
print(dic3)
print(dict4)
print(dic3[False])

student = {"name": "Java", "major": "AI", "score": 4.5}
print(student["name"])
print(student["major"])
print(student["score"])

score = {1: 3.5, 2: 4.0, 3: 4.4, 4: 5}
print(score[2])

student["major"] = "JS"
student["grade"] = "A"
score[2] = 4.5
score[4] = "5.0"
print(student)
print(score)

del student["score"]
del score[1]
print(student)
print(score)

print(student.items())  # dict_items([('name', 'Java'), ('major', 'JS'), ('grade', 'A')])
print(student.keys())  # dict_keys(['name', 'major', 'grade'])
print(student.values())  # dict_values(['Java', 'JS', 'A'])

print(list(student.items()))  # [('name', 'Java'), ('major', 'JS'), ('grade', 'A')]
print(list(student.keys()))  # ['name', 'major', 'grade']
print(list(student.values()))  # ['Java', 'JS', 'A']
