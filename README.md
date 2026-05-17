# Weather-Intelligence-Dashboard-Malavika
A real-time weather monitoring dashboard that chains three public REST APIs to deliver live conditions, 7-day forecasts, and country enrichment for up to 5 cities simultaneously.

---

##  Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch the dashboard
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Requirements

**Python:** 3.9+

**`requirements.txt` contents:**
```
streamlit>=1.32.0
requests>=2.31.0
plotly>=5.20.0
```

---

## APIs Used

### 1. Open-Meteo Geocoding
**Endpoint:** `https://geocoding-api.open-meteo.com/v1/search`  
**Purpose:** Converts a human-readable city name into geographic coordinates (latitude/longitude) plus metadata like country and administrative region.  
**Auth:** None required (free, open access)  
**Key params:** `name`, `count`, `language`, `format`

### 2. Open-Meteo Weather
**Endpoint:** `https://api.open-meteo.com/v1/forecast`  
**Purpose:** Retrieves current weather conditions and a 7-day daily forecast given a lat/lon pair.  
**Auth:** None required (free, open access)  
**Key params:** `latitude`, `longitude`, `current`, `daily`, `timezone`, `forecast_days`  
**Current fields used:** `temperature_2m`, `relative_humidity_2m`, `apparent_temperature`, `weather_code`, `wind_speed_10m`, `wind_direction_10m`, `precipitation`  
**Daily fields used:** `weather_code`, `temperature_2m_max`, `temperature_2m_min`, `precipitation_sum`, `wind_speed_10m_max`, `uv_index_max`

### 3. REST Countries
**Endpoint:** `https://restcountries.com/v3.1/name/{country}`  
**Purpose:** Enriches city data with country-level context — currency, timezone, flag emoji, and capital.  
**Auth:** None required (free, open access)  
**Key fields:** `currencies`, `timezones`, `flag`, `capital`

---

##  API Chaining Flow

```
User types city name
       │
       ▼
[Open-Meteo Geocoding]
  city → lat, lon, country
       │
       ├──────────────────────────────┐
       ▼                              ▼
[Open-Meteo Weather]          [REST Countries]
  lat/lon → conditions         country → currency,
  + 7-day forecast              timezone, flag
       │                              │
       └──────────────┬───────────────┘
                      ▼
              Unified city card
              displayed in dashboard
```

---

## Libraries Used

| Library | Purpose |
|---------|---------|
| `streamlit` | Web dashboard framework — UI rendering, state management, layout |
| `requests` | HTTP client for all three REST API calls |
| `plotly` | Interactive 7-day forecast chart (line + bar + subplots) |

> **Note:** The standard library modules `urllib.parse` (for URL encoding) and `datetime` are also used — no extra install needed.

---

##  Architecture

```
weather_dashboard/
├── app.py            # Main application (single-file Streamlit app)
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

### Key design decisions

- **`@st.cache_data(ttl=300)`** — Weather data is cached for 5 minutes per lat/lon pair to avoid hammering APIs on rerenders. Country info is cached for 1 hour (rarely changes).
- **Session state** — `st.session_state.cities` holds all tracked city data as a dictionary keyed by a normalized city slug. This persists across interactions without a database.
- **Error handling** — Each API call is wrapped in `try/except` with timeout enforcement (8s). Errors surface as user-friendly messages in the sidebar rather than crashing the app.
- **WMO weather codes** — Open-Meteo returns standardized WMO weather interpretation codes (0–99). These are mapped to human-readable descriptions and emoji icons via a lookup dict.
- **Dynamic badge coloring** — Each city card's condition badge is color-coded by weather type: amber for sunny, blue for rain, purple for storms, gray for overcast.
- **Font pairing** — Syne (headings/numbers) + Figtree (body text) chosen for distinctive, modern character over the more generic Nunito/Inter combination.

---

##  Features

1. **City Search with API Chaining** — Geocoding → Weather in sequence, with graceful error messages for unknown cities or API failures.
2. **Multi-City Dashboard** — Up to 5 cities in a responsive card grid showing temp, feels-like, humidity, wind speed/direction, and precipitation.
3. **7-Day Forecast Chart** — Interactive Plotly chart with temperature range band, precipitation bars, max wind overlay, UV index tiles with legend, and WMO weather icons per day.
4. **Country Info Enrichment** — Each city card shows the country's flag image, currency (truncated for long names), timezone, and capital from REST Countries API.
5. **Live Summary Bar** — Hero section shows real-time stats: cities tracked, average temperature, hottest and coolest city.
6. **Comparison Snapshot** — When 2+ cities are tracked, a metrics row shows side-by-side current temperature with today's high/low displayed separately.

---

##  Challenges Faced

### 1. Geocoding Ambiguity — Same City Name, Different Countries
Some city names exist in multiple countries.If the app automatically chooses the first result, it may show weather for the wrong place.
Fix: 
Get multiple city results from the API
Remove duplicate locations
Show bigger/popular cities first
Let the user choose the correct city from a list

### 2. Wrong Country Flag from REST Countries /name/ Endpoint
The app sometimes showed the wrong:
-flag
-currency
-timezone
because the country search used text matching, which could confuse similar country names or spellings.
Fix:
Instead of searching by country name, the app now uses the exact 2-letter country code from the geocoding API.


### 3. Streamlit re-render and caching behavior
Streamlit reruns the entire script on every interaction. Without `@st.cache_data`, each button click would re-fetch all three APIs for every tracked city. The TTL-based caching strategy (300s for weather, 3600s for country data) prevents redundant API calls while keeping data fresh. The trade-off is that cached data can be up to 5 minutes stale — acceptable for a weather monitor.

### 4. Forecast Graph Readability Issue

The forecast chart shows:
-rainfall as bars
-wind speed as a line
Both are placed in the same graph section but use different measurement scales:
-rainfall → millimeters (mm)
-wind speed → km/h
This can sometimes make the chart harder to read.
Fix:
-different colors were used for each scale
-labels and legends were added clearly

---

## Example Cities to Try

- Tokyo
- Mumbai
- London
- New York
- Sydney
- Cairo
- São Paulo
- Reykjavik
