import time


number = int(input('Dime que numero quieres su tabla de division'))
time.sleep(2)
for i in range(1,11):
    print(f'{number} / {i} = {number / i}')
