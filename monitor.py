#!/usr/bin/env python3
"""
Monitor ceny wegla "Groszek 26 PREMIUM" luzem (1 tona) ze strony
https://www.thmh.pl/cennik/

Jednorazowe uruchomienie (np. z crona raz dziennie):
    python3 monitor.py

Ustawienia przez zmienne srodowiskowe lub plik .env:
    TELEGRAM_BOT_TOKEN  - token bota Telegram
    TELEGRAM_CHAT_ID    - ID Twojego czatu z botem
    PRICE_URL           - (opcjonalnie) adres strony z cennikiem
    STATE_FILE          - / opcjonalnie) plik z zapisana cena, domyslnie state.txt
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime

SECTION_NAME = "Groszek 26 PREMIUM"


a--- obsluga pliku .env ---