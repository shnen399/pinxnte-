import feedparser

NEWS_FEEDS = [
    "https://tw.news.yahoo.com/rss",
    "https://www.ettoday.net/news/news-list-2020-11-01-0.rss"
]

def fetch_hot_news(limit=3):
    articles = []
    for url in NEWS_FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:limit]:
            articles.append({"title": entry.title, "content": entry.summary})
    return articles