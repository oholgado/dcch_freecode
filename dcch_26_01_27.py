import datetime
import time

def odd_or_even_day(timestamp):

    #timestamp = int(timestamp * 0.001)
    #date_time = time.time(timestamp / 1e3)
    date_time = time.strftime("%d: %m: %Y, %H: %M: %S", time.gmtime(timestamp / 1e3))
    date_time = date_time.split(":")
    date_time[0] = int(date_time[0])
    if date_time[0] % 2 == 0:
        timestamp = "even"
    else:
        timestamp = "odd"
    #print(type(date_time))
    #print(date_time)
    return timestamp

odd_or_even_day(1769472000000)

