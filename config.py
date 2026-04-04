import os
from dotenv import load_dotenv
load_dotenv()
class Config:
    
    def __init__(self):
        pass
    def get_key(self):
        api_key = "579b464db66ec23bdd0000016620bc6c6d3c46bd63dccb4c5743cc7c"
        return api_key

config = Config()