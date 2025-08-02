from apscheduler.schedulers.background import BackgroundScheduler
from news_fetcher import fetch_hot_news
from pixnet_client import login_and_post
from keywords_helper import generate_longtail_keywords

def job():
    articles = fetch_hot_news(limit=1)
    for art in articles:
        keywords = generate_longtail_keywords(art["content"])
        final_content = art["content"] + "\n\n關鍵字：" + ", ".join(keywords)
        login_and_post(art["title"], final_content)

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(job, "interval", seconds=180)
    scheduler.start()
    print("Scheduler started: every 180 seconds")