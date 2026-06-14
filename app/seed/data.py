from datetime import date

directors = [
    {"id": 1, "name": "Christopher Nolan", "dob": date(1970, 7, 30)},
    {"id": 2, "name": "Zack Snyder", "dob": date(1966, 3, 1)},
    {"id": 3, "name": "Matt Reeves", "dob": date(1966, 4, 27)},
    {"id": 4, "name": "Eli Roth", "dob": date(1972, 4, 18)},
    {"id": 5, "name": "Justin Lin", "dob": date(1971, 10, 11)},
    {"id": 6, "name": "Bong Joon-ho", "dob": date(1969, 9, 14)},
    {"id": 7, "name": "Taika Waititi", "dob": date(1975, 8, 16)},
    {"id": 8, "name": "David Ayer", "dob": date(1968, 1, 18)},
    {"id": 9, "name": "Jon M. Chu", "dob": date(1979, 11, 2)},
]

actors = [
    {"id": 1, "name": "Cillian Murphy", "dob": date(1976, 5, 25)},
    {"id": 2, "name": "Robert Downey Jr.", "dob": date(1965, 4, 4)},
    {"id": 3, "name": "Gerard Butler", "dob": date(1969, 11, 13)},
    {"id": 4, "name": "Lena Headey", "dob": date(1973, 10, 3)},
    {"id": 5, "name": "Robert Pattinson", "dob": date(1986, 5, 13)},
    {"id": 6, "name": "Zoë Kravitz", "dob": date(1988, 12, 1)},
    {"id": 7, "name": "Cate Blanchett", "dob": date(1969, 5, 14)},
    {"id": 8, "name": "Kevin Hart", "dob": date(1979, 7, 6)},
    {"id": 9, "name": "Vin Diesel", "dob": date(1967, 7, 18)},
    {"id": 10, "name": "Paul Walker", "dob": date(1973, 9, 12)},
    {"id": 11, "name": "Song Kang-ho", "dob": date(1967, 1, 17)},
    {"id": 12, "name": "Choi Woo-shik", "dob": date(1990, 3, 26)},
    {"id": 13, "name": "Chris Hemsworth", "dob": date(1983, 8, 11)},
    {"id": 14, "name": "Tom Hiddleston", "dob": date(1981, 2, 9)},
    {"id": 15, "name": "Will Smith", "dob": date(1968, 9, 25)},
    {"id": 16, "name": "Margot Robbie", "dob": date(1990, 7, 2)},
    {"id": 17, "name": "Cynthia Erivo", "dob": date(1987, 1, 8)},
    {"id": 18, "name": "Ariana Grande", "dob": date(1993, 6, 26)}
]

genres = [
    {"id": 1, "name": "Action"},
    {"id": 2, "name": "Drama"},
    {"id": 3, "name": "Sci-Fi"},
    {"id": 4, "name": "Comedy"},
    {"id": 5, "name": "Thriller"},
    {"id": 6, "name": "Fantasy"},
    {"id": 7, "name": "Adventure"}
]

movies = [
    {
        "id": 1,
        "title": "Oppenheimer",
        "director_id": 1,
        "release_year": 2023,
        "image": "Oppenheimer.jpg"
    },
    {
        "id": 2,
        "title": "300",
        "director_id": 2,
        "release_year": 2006,
        "image": "300.jpg"
    },
    {
        "id": 3,
        "title": "The Batman",
        "director_id": 3,
        "release_year": 2022,
        "image": "batman.jpg"
    },
    {
        "id": 4,
        "title": "Borderlands",
        "director_id": 4,
        "release_year": 2024,
        "image": "borderland.jpg"
    },
    {
        "id": 5,
        "title": "Fast & Furious",
        "director_id": 5,
        "release_year": 2009,
        "image": "fast&furious.jpg"
    },
    {
        "id": 6,
        "title": "Parasite",
        "director_id": 6,
        "release_year": 2019,
        "image": "parasite.jpg"
    },
    {
        "id": 7,
        "title": "Thor: Ragnarok",
        "director_id": 7,
        "release_year": 2017,
        "image": "thor.jpg"
    },
    {
        "id": 8,
        "title": "Suicide Squad",
        "director_id": 8,
        "release_year": 2016,
        "image": "suicide-squad.jpg"
    },
    {
        "id": 9,
        "title": "Wicked",
        "director_id": 9,
        "release_year": 2024,
        "image": "wicked.jpg"
    },
    {
        "id": 10,
        "title": "Inception",
        "director_id": 1,
        "release_year": 2015,
        "image": "inception.jpg"
    },
    {
        "id": 11,
        "title": "Peaky blinder",
        "director_id": 3,
        "release_year": 2016,
        "image": "peaky.jpg"
    }
]

movies_actor = [
    {"id": 1, "movie_id": 1, "actor_id": 1},
    {"id": 2, "movie_id": 1, "actor_id": 2},

    {"id": 3, "movie_id": 2, "actor_id": 3},
    {"id": 4, "movie_id": 2, "actor_id": 4},

    {"id": 5, "movie_id": 3, "actor_id": 5},
    {"id": 6, "movie_id": 3, "actor_id": 6},

    {"id": 7, "movie_id": 4, "actor_id": 7},
    {"id": 8, "movie_id": 4, "actor_id": 8},

    {"id": 9, "movie_id": 5, "actor_id": 9},
    {"id": 10, "movie_id": 5, "actor_id": 10},

    {"id": 11, "movie_id": 6, "actor_id": 11},
    {"id": 12, "movie_id": 6, "actor_id": 12},

    {"id": 13, "movie_id": 7, "actor_id": 13},
    {"id": 14, "movie_id": 7, "actor_id": 14},

    {"id": 15, "movie_id": 8, "actor_id": 15},
    {"id": 16, "movie_id": 8, "actor_id": 16},

    {"id": 17, "movie_id": 9, "actor_id": 17},
    {"id": 18, "movie_id": 9, "actor_id": 18},

    {"id": 19, "movie_id": 10, "actor_id": 2},
    {"id": 19, "movie_id": 10, "actor_id": 3},

    {"id": 20, "movie_id": 11, "actor_id": 1},
    {"id": 20, "movie_id": 11, "actor_id": 5},
]

movies_genre = [
    {"id": 1, "movie_id": 1, "genre_id": 2},
    {"id": 2, "movie_id": 2, "genre_id": 1},
    {"id": 3, "movie_id": 3, "genre_id": 1},
    {"id": 4, "movie_id": 3, "genre_id": 5},
    {"id": 5, "movie_id": 4, "genre_id": 7},
    {"id": 6, "movie_id": 5, "genre_id": 1},
    {"id": 7, "movie_id": 6, "genre_id": 2},
    {"id": 8, "movie_id": 6, "genre_id": 5},
    {"id": 9, "movie_id": 7, "genre_id": 6},
    {"id": 10, "movie_id": 7, "genre_id": 4},
    {"id": 11, "movie_id": 8, "genre_id": 1},
    {"id": 12, "movie_id": 9, "genre_id": 6},
    {"id": 13, "movie_id": 10, "genre_id": 3},
    {"id": 14, "movie_id": 11, "genre_id": 4},
]