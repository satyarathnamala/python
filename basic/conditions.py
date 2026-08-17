age = 19
if age >= 18:
    print("You are eligible to vote.")
elif age < 18:
    print("you are not eligible to vote.")

n = 4

for nn in range(0,n):
    print(nn)

a = ["test", 'test1', 'test2', 'test3']
print(len(a))
for idx in range(len(a)):
    print(a[idx])


cnt = 0
while (cnt < 4 ):
    cnt = cnt + 1
    print("Hello geeks")

while(False):
    print("True Message , Printed")

for i in range(1, 5):
    for j in range(i):
        print ('*', end=' ')
    print()

for j in range(2,10,1):
    print(j)