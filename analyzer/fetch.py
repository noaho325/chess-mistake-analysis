# downloads all my games from the chess.com api and saves them by month

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

import config

# main folder for downloaded games
# each player gets their own folder inside it
RAW_DIR = Path("data/raw")


# gets the data from one link
# if chess.com says too many requests it waits 10 seconds and tries again
def get_json(url):
    headers = {"User-Agent": config.USER_AGENT}
    for attempt in range(4):
        response = requests.get(url, headers=headers, timeout=30)

        # 429 means too many requests so wait and try again
        if response.status_code == 429:
            print("Rate limited, waiting 10 seconds...")
            time.sleep(10)
            continue

        # 404 means not found which usually means the username is wrong
        if response.status_code == 404:
            raise SystemExit(f"Not found: {url}\nCheck USERNAME in config.py")

        # stop if there is any other error
        response.raise_for_status()
        return response.json()

    raise SystemExit(f"Gave up after repeated rate limits: {url}")


# asks chess.com for the list of months the player has games in
def list_archives(username):
    url = f"https://api.chess.com/pub/player/{username}/games/archives"
    return get_json(url)["archives"]


# goes through every month and saves it in the player's own folder
# months already saved get skipped
# the current month always downloads again because it still gets new games
def download_all(username):
    username = username.lower()
    player_dir = RAW_DIR / username
    player_dir.mkdir(parents=True, exist_ok=True)

    now = datetime.now(timezone.utc)
    current_month = f"{now.year}_{now.month:02d}"

    downloaded = 0
    skipped = 0
    total_games = 0

    for url in list_archives(username):
        # the link ends with the year and month so grab those for the file name
        year, month = url.rstrip("/").split("/")[-2:]
        name = f"{year}_{month}"
        path = player_dir / f"{name}.json"

        if path.exists() and name != current_month:
            # already have this month so just read it
            skipped += 1
            data = json.loads(path.read_text())
        else:
            # dont have it yet so download and save it
            data = get_json(url)
            path.write_text(json.dumps(data))
            downloaded += 1
            # wait a second so i dont spam the api
            time.sleep(1)

        total_games += len(data["games"])

    return downloaded, skipped, total_games
