numbers=[1,2,3,4,5]
squares=[number * number for number in numbers]
print (squares)

numbers=[1,2,3,4,5,6]
even_numbers=[number for number in numbers if number % 2 == 0]
print(even_numbers)

words = ["hello","python","coding"]
uppercase = [word.upper() for word in words]
print(uppercase)

words = ["cat", "elephant","dag","tiger"]
short_words=[word for word in words if len(word) <=4]
print(short_words)

student = [
    {"name":"abhinaya","score":90},
    {"name":"priya","score":75},
    {"name":"nidhi","score":85}
]
names = [student["name"] for student in student if student["score"] >=80]
print(names)