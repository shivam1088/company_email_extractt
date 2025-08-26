
import requests
import base64
from fastapi import HTTPException
from app.core import settings
import json
import logging
import re
logger = logging.getLogger("app_logger")
class CleanContent:
    """
    Cleans and processes content, particularly JSON data.
    """
    def __init__(self) -> None:
        pass
   
    def extract_json(self,content):
        """
        Extract the JSON data from the given content.
        """
        json_match = re.search(r"```json(.*?)```", content, re.DOTALL)
        if json_match:
            return json.loads(json_match.group(1).strip())
        return None
    

clean_content= CleanContent()