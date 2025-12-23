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

OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

# =========================
# DEFAULT SETTINGS
# =========================
DEFAULT_CITY = "Istanbul"

# =========================
# TURKEY BOUNDING BOX
# =========================
TURKEY_MIN_LAT = 35.5
TURKEY_MAX_LAT = 42.5
TURKEY_MIN_LON = 25.0
TURKEY_MAX_LON = 45.0


