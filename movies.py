movies=[
    {"title":"Inception",
     "year":2010,
     "rating":8.8,
     "genre":"sci-fi"
     },
     {"title":"Intersteller",
      "year":2024,
      "rating":8.7,
      "genre":"sci-fi"
      },
      {"title":"whiplash",
       "year":2014,
       "rating":8.7,
       "genre":"drama"
       },
       {"title":"the dark knight",
        "year":2008,
        "rating":9.0,
        "genre":"action"
        },
        {"title":"the matrix",
         "year":1999,
         "rating":8.7,
         "genre":"sci-fi"
         }]

titles=[movie["title"] for movie in movies]
print(titles)

high_rated_titles = [
    movie["title"]
    for movie in movies
    if movie ["rating"]>=8.7
]
print(high_rated_titles)

recent_titles = [
    movie["title"]
    for movie in movies if movie["year"]>= 2000
]
print(recent_titles)

sci_fi_titles = [
      movie["title"]
      for movie in movies
      if movie["genre"] == "sci-fi"
  ]

print(sci_fi_titles)


ratings = [movie["rating"] for movie in movies]

print(ratings)


  
average_rating = sum(ratings) / len(ratings)

print(f"Average rating: {average_rating:.1f}")


