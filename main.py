from fastapi import FastAPI, BackgroundTasks
from scheduler import start_scheduler
from pixnet_client import login_and_post
from news_fetcher import fetch_hot_news

app = FastAPI(title="PIXNET Auto Poster v3")

@app.on_event("startup")
def startup_event():
    start_scheduler()

@app.get("/")
def home():
    return {"message": "PIXNET Auto Poster is running"}

@app.post("/manual-post")
async def manual_post(background_tasks: BackgroundTasks):
    news = fetch_hot_news(limit=1)[0]
    background_tasks.add_task(login_and_post, news["title"], news["content"])
    return {"status": "Manual post started"}