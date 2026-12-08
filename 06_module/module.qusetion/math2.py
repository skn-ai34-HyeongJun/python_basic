import math

list = [10,12,8,15,9]
avg = sum(list) / len(list)

count = 0

for i in list:
    if i > avg:
        count += 1

print("매일 처리한 평균 업무량 = " , avg)
print("평균 업무량보다 많이 처리한 날의 개수 =", count)

