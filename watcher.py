import json
import os
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "")
ZIP_CODE = "29437"

STORES = {
    "Walmart": "https://www.walmart.com/search?q=pokemon+trading+cards",
    "GameStop": "https://www.gamestop.com/search/?q=pokemon+cards",
    "CVS": "https://www.cvs.com/shop/search?searchTerm=pokemon+cards",
    "Dollar General": "https://www.dollargeneral.com/search?q=pokemon+cards",
    "Family Dollar": "https://www.familydollar.com/search?q=pokemon+cards",
}

PRODUCT_WORDS = re.compile(
    r"booster|pack|tin|box|etb|elite trainer|bundle|collection|blister|display",
    re.I,
)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gec
