# step 1 downloads all my games from chess.com

import config
from analyzer.fetch import download_all

downloaded, skipped, total = download_all(config.USERNAME)

print(f"Months downloaded: {downloaded}")
print(f"Months skipped (already saved): {skipped}")
print(f"Total games: {total}")
