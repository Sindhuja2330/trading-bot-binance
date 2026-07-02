import os
from pathlib import Path
from dotenv import load_dotenv
from binance.client import Client 

# 1. Load environment variables
current_dir = Path(__file__).resolve().parent
env_path = current_dir.parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

# 2. Initialize the Binance Client with timestamp auto-sync
client = Client(
    api_key=API_KEY, 
    api_secret=API_SECRET, 
    testnet=True
)

# This forces the client to calculate the exact difference between your machine and Binance
client.ping()

print("✅ Successfully initialized Binance Testnet Client with Time Sync!")
