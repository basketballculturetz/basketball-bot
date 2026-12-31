
import os,json,urllib.request,urllib.parse
from datetime import date
themes=["basketball dunk","basketball block","basketball dribbling","basketball three point","basketball dunk","basketball crossover","basketball streetball"]
quotes=["Hard work beats talent when talent doesn't work hard.","Champions keep playing until they get it right.","You miss 100% of the shots you don't take.","Defense wins championships.","Basketball is not just a game, it's a lifestyle."]
today=date.today()
query=themes[today.weekday()]
quote=quotes[today.toordinal()%len(quotes)]
key=os.environ["PIXABAY_API_KEY"].strip()
url="https://pixabay.com/api/videos/?"+urllib.parse.urlencode({"key":key,"q":query,"per_page":20,"safesearch":"true"})
req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
data=json.load(urllib.request.urlopen(req))
hits=data.get("hits",[])
print("Theme:",query)
print("Quote:",quote)
print("Videos found:",len(hits))
if hits:
    v=hits[today.toordinal()%len(hits)]
    print("Video page:",v["pageURL"])
    print("Video file:",v["videos"]["medium"]["url"])
    print("CAPTION:",quote,"#basketball #nba #hoops #ballislife")
