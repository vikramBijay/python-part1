# timer program 

import time

mytime= int(input('enter the time in sec: '))

for x in range(mytime, 0 , -1):
    sec= x % 60
    min = int(x / 60) % 60
    hr = int(x / 3600)

    print(f"{hr:02} : {min:02} : {sec:02}")

    time.sleep(1)

print('times up')