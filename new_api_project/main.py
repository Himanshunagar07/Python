import requests

query = input("what type of news are you intrested?? : ")
api = "83896442b56e4ca49e3372cc42556736"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-12-29&to=2026-12-29&sortBy=popularity&apiKey={api}"

print(url)
r = requests.get(url)

data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(index+1, article["title"],article["url"])
    print("\n***************************************\n")
    