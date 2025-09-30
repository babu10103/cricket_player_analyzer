import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'mysql'),  
    'database': os.getenv('DB_NAME', 'cricket_db'),
    'port': int(os.getenv('DB_PORT', 3306))
}

# Analysis parameters
MIN_BALLS_FACED = 50  # Minimum balls faced for batter analysis
MIN_OVERS_BOWLED = 10  # Minimum overs bowled for bowler analysis
MIN_MATCHES = 5  # Minimum matches for reliable analysis

# Performance thresholds
BATTER_AVERAGE_THRESHOLD = 30
BATTER_STRIKE_RATE_THRESHOLD = 120
BOWLER_ECONOMY_THRESHOLD = 6.0
BOWLER_AVERAGE_THRESHOLD = 30
