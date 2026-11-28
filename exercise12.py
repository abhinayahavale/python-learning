point=(10,20)
print(point[0])
print(point[1])

x,y=point
print(x)
print(y)

a=5
b=10
a,b = b,a
print(a)
print(b)

def min_max(nums):
    return min(nums),max(nums)
nums=[4,8,2,9]
low,high = min_max(nums)
print("low=",low)
print("high=",high)

results = [
    ("Abhinaya", 90),
    ("Priya", 75),
    ("Nidhi", 85)
]

for name, score in results:
    print(name, "scored", score)