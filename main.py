city = input("Ënter your City Name:")
temp = float(input("Enter todays temperature in C:"))

if temp > 35:
    print("Warning: It is very hot today!")
if temp > 25:
    print("Great Day to go outside")
else:
    print("Grab a jacket before you go out!")
if temp> 35:
    print("Scorching hot")
elif temp > 25 :
    print("Warm and Sunny")
elif temp > 15:
    print("Cool and breezy")
else:
    print("Cold - stay warm")

import datetime
import calendar

now = datetime.datetime.now()
print("City:", city)
print("Time now", now)

print(calendar.calendar(now.year))