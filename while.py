#while
ps="1223"
for i in range (4):
    password= input('Parol:')
    if password==ps:
     print('Xush kelibsiz!')
     break
    else:
     print('parol xato')

a=True
while a:
  password= input('Parolni kiriting:')
  if password==ps:
     print('Xush kelibsiz')
     a=False
  else:
    print('Xato Parol')