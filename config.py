USERNAME = "st_orm"
USER_AGENT = "chess-mistake-analysis (github.com/noaho325/chess-mistake-analysis)"

# Stockfish path
ENGINE_PATH = "/opt/homebrew/bin/stockfish"
ENGINE_DEPTH = 12
ENGINE_THREADS = 2

# Which games to analyse 
TIME_CLASSES = ["bullet", "blitz", "rapid"]

# Mistake thresholds
INACCURACY = 5
MISTAKE = 10
BLUNDER = 15

# Time settings
LOCAL_TZ = "America/Toronto"
SESSION_GAP_MIN = 30
