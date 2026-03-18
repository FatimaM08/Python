import os
p=os.getcwd()
print(p)
if not os.path.exists('TempDir'):
    os.mkdir('TempDir')
os.chdir('D:/')
print(os.getch())
user='mac'
age=20
amount=100.12
print('ab',end='')
print('12',end='')
print('**********',end='')