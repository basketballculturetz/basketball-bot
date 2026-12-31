
import os, json, urllib.request, urllib.parse
from datetime import date

themes = {
    0: "basketball dunk",
    1: "basketball block",
    2: "basketball dribbling",
    3: "basketball three point",
    4: "basketball dunk",
    5: "basketball crossover",
    6: "basketball streetball",
}

quotes = [
    "Hard work beats talent when talent doesn't work hard.",
    "Champions keep playing until they get it right.",
    "You miss 100% of the shots you don't take.",
    "Defense wins championships.",
    "It's not about the shoes, it's about what you do in them.",
    "Great players are willing to give up their own personal achievement for the achievement of the group.",
    "Basketball is not just a game, it's a lifestyle.",
]

today = date.today()
query = themes[today.weekday()]
quote = quotes[today.toordinal() % len(quotes)]
key = os.environ["PIXABAY_API_KEY"]

url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode({
    "key": key,
    "q": query,
    "per_page": 20,
    "safesearch": "true",
})

with urllib.request.urlopen(url) as r:
    data = json.load(r)

hits = data.get("hits", [])
print("Theme:", query)
print("Quote:", quote)
print("Videos found:", len(hits))

if hits:
    video = hits[today.toordinal() % len(hits)]
    video_url = video["videos"]["medium"]["url"]
    print("Video page:", video["pageURL"])
    print("Video file:", video_url)

    caption = f'"{quote}"\n\n#basketball #nba #hoops #ballislife'
    print("\nCAPTION:\n", caption)
