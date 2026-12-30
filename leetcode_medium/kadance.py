arr = [-2, -3, -7, -2, -10, -4]

cur = arr[0]
res = arr[0]

start = 0
end = 0
temp_start = 0

for i in range(1, len(arr)):
    if arr[i] > cur + arr[i]:
        cur = arr[i]
        temp_start = i
    else:
        cur += arr[i]

    if cur > res:
        res = cur
        start = temp_start
        end = i

print(res, start, end)