from datetime import date

posts = [
    "Basketball is more than a game, it is a culture. 🏀",
    "Legends are made in the moments nobody is watching. 🔥",
    "Streetball raised us. The court made us family. 🏀",
    "Every great player started with one dream and one ball.",
    "Respect the game, respect the culture. 🏀",
    "Champions keep playing until they get it right.",
    "The bounce never lies. Ball is life. 🔥",
]

today = date.today()
post = posts[today.toordinal() % len(posts)]

print("Today's basketball post:")
print(post)
