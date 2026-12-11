import random
counts={
    1:0,
    2:0,
    3:0,
    4:0,
    5:0,
    6:0
}

for i in range(100):
    face = random.randint(1,6)
    counts[face] += 1
    for face in range (1,7):
        stars = "*" * counts[face]
        print(f"{face}:{stars}({counts[face]})")