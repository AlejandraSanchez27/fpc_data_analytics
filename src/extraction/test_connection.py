# This script tests the connection to the API by checking if the API key is loaded from the environment variables.
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_FOOTBALL_KEY")

if api_key:
    print("API key loaded successfully")
else:
    print("API key not found")