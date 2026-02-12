import time 
time_clock = int(input("enter your time in seconds: "))

for x in  range (time_clock, 1 ,-1):
    second =  x % 30
    minute = int (x /60)% 60
    hours = int(x /3600) % 3600
    print(f"{hours:02} :{minute:02}:{second :02}")
    time.sleep(2)


print("time up game over")