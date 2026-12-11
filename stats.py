def min_max_avg(nums):
    low = min(nums)
    high = max(nums)
    average = sum(nums) / len(nums)
    return low, high, average
numbers = [4,8,2,9,5]
low, high, avg = min_max_avg(numbers)
print("minimum:",low)
print("maximum:", high)
print(f"average:{avg:.1f}")


def split_even_odd(nums):
    evens = [number for number in nums if number % 2 == 0]
    odds = [number for number in nums if number % 2 != 0]
    return evens, odds
evens, odds = split_even_odd(numbers)
print("even numbers:",evens)
print("odd numbers:", odds)
results = [ ("abhi", 85),("naya", 92),("nidhi", 90)]
for name, score in results:
    print(f"{name} scored {score}")
highest_person = max(results, key=lambda result: result[1])
print(f"Highest score:{highest_person[0]} scored{highest_person[1]}")
