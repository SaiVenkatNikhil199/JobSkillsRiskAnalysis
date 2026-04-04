import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from config import config

import requests
key = config.get_key()
# print(key)
class Jan_API:
    def __init__(self):
        self.key = f"{key}"
        self.format = "json"
        self.url = "https://api.data.gov.in/resource/3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"
    
    def get_data(self,limit,state):
        params = {
            "api-key" : f"{self.key}",
            "format" : self.format,
            "limit" : limit,
            "filters[state]" : state
        }
        
        response = requests.get(self.url, params=params)

        return response