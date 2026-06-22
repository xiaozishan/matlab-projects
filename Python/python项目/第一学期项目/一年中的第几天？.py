def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False
mounth_days = [0,31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
day=0
year=int(input("请输入年份："))
m=int(input("请输入月份："))
d=int(input("请输入日期："))
if is_leap_year(year):
    mounth_days[2]=29
for i in range(1,m):
    day+=mounth_days[i]
day+=d
print(f"{year}年的第{day}天")