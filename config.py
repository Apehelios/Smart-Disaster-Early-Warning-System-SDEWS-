import os

# =========================
# API KEYS
# =========================
OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")

# =========================
# API URLS
# =========================
USGS_EARTHQUAKE_URL = (
    "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.geojson"
)
# OpenWeatherMap current weather endpoint
OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

# =========================
# DEFAULT SETTINGS
# =========================

# Default city for weather monitoring
DEFAULT_CITY = "Istanbul"



