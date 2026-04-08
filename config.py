import os
from dotenv import load_dotenv
load_dotenv()
class Config:
    
    def __init__(self):
        pass
    def get_key(self):
        api_key = os.getenv("API_KEY")
        return api_key

config = Config()