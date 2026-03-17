import praw
import os
import random
from dotenv import load_dotenv

load_dotenv() 

# Reddit app credentials (do not share these publicly)
reddit = praw.Reddit(
    client_id="x0-s9IIq4QznA0UxhdjK2w",
    client_secret="lz3V0wcKvIlr1m0fxmhvNzhZKrQvmg",
    user_agent="RedstaApp/0.1 by labhesh"
)

def fetch_image_post(subreddit_name):
    sub = reddit.subreddit(subreddit_name)

    methods = [
        lambda: sub.hot(limit=100),
        lambda: sub.new(limit=100),
        lambda: sub.rising(limit=100),
        lambda: sub.top(time_filter=random.choice(["day", "week", "month"]), limit=100)
    ]
    fetch_method = random.choice(methods)

    image_posts = []
    for post in sub.hot(limit=1000):  # 10k may timeout sometimes
        if post.stickied:
            continue

        url = post.url.lower()

        if (
            any(domain in url for domain in ["i.redd.it", "i.imgur.com", "preview.redd.it"])
            and url.endswith((".jpg", ".jpeg", ".png"))
        ):
            image_posts.append(post)

    if image_posts:
        post = random.choice(image_posts)
        return {
            "title": post.title,
            "author": post.author.name if post.author else "unknown",
            "image_url": post.url
        }

    print("❌ No valid image post found.")
    return None

