import streamlit as st
import requests
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

st.set_page_config(
    page_title="WeatherScope",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Inter:wght@300;400;500;600&display=swap');

* { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.stApp { background: #f0f5ff; }
section[data-testid="stSidebar"] > div {
  background: #ffffff;
  border-right: 1px solid #e2e8f0;
  padding-top: 2rem;
}

/* ── STEP 2: search icon via background-image ── */
.stTextInput > div > div > input {
  background-color: #f8faff;
  border: 2px solid #e0e7ff;
  border-radius: 14px;
  color: #1e293b;
  font-family: 'Inter', sans-serif;
  font-size: 0.95rem;
  padding: 0.6rem 1rem 0.6rem 2.4rem;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='15' height='15' viewBox='0 0 24 24' fill='none' stroke='%2394a3b8' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='8'/%3E%3Cline x1='21' y1='21' x2='16.65' y2='16.65'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: 0.75rem center;
  background-size: 15px 15px;
}
.stTextInput > div > div > input:focus {
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.12);
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='15' height='15' viewBox='0 0 24 24' fill='none' stroke='%236366f1' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='8'/%3E%3Cline x1='21' y1='21' x2='16.65' y2='16.65'/%3E%3C/svg%3E");
}

/* ── STEP 3: scoped Add City button — outlined indigo ── */
div.add-city-btn .stButton > button {
  background: #ffffff;
  color: #6366f1 !important;
  border: 1.5px solid #6366f1;
  border-radius: 14px;
  font-family: 'Nunito', sans-serif;
  font-size: 0.88rem;
  font-weight: 700;
  padding: 0.6rem 1rem;
  transition: all 0.15s ease;
  width: 100%;
  letter-spacing: 0.01em;
}
div.add-city-btn .stButton > button:hover {
  background: #eef2ff;
  border-color: #4f46e5;
  color: #4f46e5 !important;
  transform: none;
  box-shadow: none;
}
div.add-city-btn .stButton > button:active {
  background: #e0e7ff;
  transform: scale(0.98);
}

/* ── Clear All + other sidebar buttons — muted style ── */
div.clear-all-btn .stButton > button {
  background: #fff5f5;
  color: #ef4444 !important;
  border: 1.5px solid #fecaca;
  border-radius: 10px;
  font-family: 'Inter', sans-serif;
  font-size: 0.8rem;
  font-weight: 600;
  padding: 0.4rem 0.8rem;
  transition: all 0.15s ease;
}
div.clear-all-btn .stButton > button:hover {
  background: #fef2f2;
  border-color: #fca5a5;
}

/* ── Forecast tab switcher buttons ── */
.stButton > button {
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  color: #ffffff !important;
  border: none;
  border-radius: 14px;
  font-family: 'Nunito', sans-serif;
  font-size: 0.9rem;
  font-weight: 800;
  padding: 0.6rem 1rem;
  transition: all 0.2s ease;
  width: 100%;
  letter-spacing: 0.01em;
}
.stButton > button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(99,102,241,0.35);
}

.city-card {
  background: #ffffff;
  border-radius: 24px;
  padding: 2rem;
  margin-bottom: 0.5rem;
  box-shadow: 0 2px 12px rgba(99,102,241,0.07), 0 1px 3px rgba(0,0,0,0.04);
  border: 1.5px solid #e8eeff;
  position: relative;
  transition: box-shadow 0.2s ease;
}
.city-card:hover {
  box-shadow: 0 8px 32px rgba(99,102,241,0.13), 0 2px 8px rgba(0,0,0,0.06);
}
.card-top-bar {
  height: 4px;
  background: linear-gradient(90deg, #6366f1, #a78bfa, #38bdf8);
  position: absolute;
  top: 0; left: 0; right: 0;
  border-radius: 24px 24px 0 0;
}
.city-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  margin-bottom: 1.2rem;
}
.city-name {
  font-family: 'Nunito', sans-serif;
  font-size: 1.35rem;
  font-weight: 900;
  color: #1e293b;
  line-height: 1.2;
}
.city-sub {
  font-size: 0.78rem;
  color: #475569;
  font-weight: 600;
  margin-top: 2px;
}
.weather-icon-big { font-size: 2.8rem; line-height: 1; }
.temp-row { display: flex; align-items: baseline; gap: 0.5rem; margin-bottom: 0.3rem; }
.temp-main {
  font-family: 'Nunito', sans-serif;
  font-size: 3.8rem;
  font-weight: 900;
  color: #1e293b;
  line-height: 1;
}
.temp-unit {
  font-family: 'Nunito', sans-serif;
  font-size: 1.5rem;
  font-weight: 700;
  color: #94a3b8;
}
.feels-like { font-size: 0.82rem; color: #475569; font-weight: 500; margin-bottom: 1.2rem; }
.weather-label {
  display: inline-block;
  background: #eef2ff;
  color: #6366f1;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  margin-bottom: 1.4rem;
  font-family: 'Nunito', sans-serif;
}
.stat-grid {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 0.6rem;
  margin-bottom: 1.2rem;
}
.stat-box {
  background: #f8faff;
  border: 1px solid #e8eeff;
  border-radius: 14px;
  padding: 0.65rem 0.5rem;
  text-align: center;
}
.stat-icon { font-size: 1.1rem; display: block; margin-bottom: 2px; }
.stat-value {
  font-family: 'Nunito', sans-serif;
  font-size: 0.95rem;
  font-weight: 800;
  color: #1e293b;
  display: block;
}
.stat-label {
  font-size: 0.65rem;
  color: #475569;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  display: block;
}
.info-row { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 0.8rem; }
.info-chip {
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  padding: 0.3rem 0.7rem;
  font-size: 0.75rem;
  color: #334155;
  font-weight: 700;
}
.updated-time { font-size: 0.68rem; color: #94a3b8; text-align: right; margin-top: 0.5rem; }

.sidebar-city-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.65rem 0.9rem;
  border-radius: 12px;
  margin-bottom: 0.4rem;
  background: #f8faff;
  border: 1.5px solid #e8eeff;
}
.sidebar-city-name {
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 0.88rem;
  color: #1e293b;
}
.sidebar-city-temp {
  font-family: 'Nunito', sans-serif;
  font-weight: 900;
  font-size: 1rem;
  color: #6366f1;
}
.section-header {
  font-family: 'Nunito', sans-serif;
  font-size: 1.1rem;
  font-weight: 900;
  color: #1e293b;
  margin: 2.5rem 0 1.2rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.section-header::after {
  content: '';
  flex: 1;
  height: 2px;
  background: linear-gradient(90deg, #e8eeff, transparent);
  border-radius: 1px;
}
.hero-wrap {
  padding: 2rem 0 1.5rem;
  border-bottom: 2px solid #e8eeff;
  margin-bottom: 2rem;
}
.hero-title {
  font-family: 'Nunito', sans-serif;
  font-size: 2.4rem;
  font-weight: 900;
  color: #1e293b;
  line-height: 1;
  margin-bottom: 0.3rem;
}
.hero-title span { color: #6366f1; }
.hero-sub { color: #94a3b8; font-size: 0.88rem; font-weight: 500; }

div[data-testid="stMetricValue"] {
  font-family: 'Nunito', sans-serif !important;
  font-weight: 900 !important;
  color: #6366f1 !important;
  font-size: 1.6rem !important;
}
div[data-testid="stMetricLabel"] {
  font-family: 'Nunito', sans-serif !important;
  font-weight: 700 !important;
  color: #475569 !important;
}
[data-testid="stMetric"] {
  background: #ffffff;
  border: 1.5px solid #e8eeff;
  border-radius: 18px;
  padding: 1.2rem 1.4rem !important;
  box-shadow: 0 1px 6px rgba(99,102,241,0.06);
}
.sidebar-label {
  font-size: 0.68rem;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: #94a3b8;
  font-weight: 700;
  margin-bottom: 0.6rem;
  margin-top: 1.2rem;
}
</style>

<script>
/* ── STEP 1: kill browser autocomplete dropdown ── */
function disableAutocomplete() {
  const inputs = window.parent.document.querySelectorAll('input[type="text"]');
  inputs.forEach(el => {
    el.setAttribute('autocomplete', 'new-password');
    el.setAttribute('autocorrect', 'off');
    el.setAttribute('autocapitalize', 'off');
    el.setAttribute('spellcheck', 'false');
  });
}
disableAutocomplete();
const observer = new MutationObserver(disableAutocomplete);
observer.observe(window.parent.document.body, { childList: true, subtree: true });
</script>
""", unsafe_allow_html=True)

WMO_CODES = {
    0: ("Clear Sky", "☀️"), 1: ("Mainly Clear", "🌤️"), 2: ("Partly Cloudy", "⛅"),
    3: ("Overcast", "☁️"), 45: ("Foggy", "🌫️"), 48: ("Icy Fog", "🌫️"),
    51: ("Light Drizzle", "🌦️"), 53: ("Drizzle", "🌦️"), 55: ("Heavy Drizzle", "🌧️"),
    61: ("Light Rain", "🌧️"), 63: ("Rain", "🌧️"), 65: ("Heavy Rain", "🌧️"),
    71: ("Light Snow", "❄️"), 73: ("Snow", "❄️"), 75: ("Heavy Snow", "❄️"),
    77: ("Snow Grains", "🌨️"), 80: ("Light Showers", "🌦️"), 81: ("Showers", "🌦️"),
    82: ("Violent Showers", "⛈️"), 85: ("Snow Showers", "🌨️"), 86: ("Heavy Snow Showers", "🌨️"),
    95: ("Thunderstorm", "⛈️"), 96: ("Thunderstorm+Hail", "⛈️"), 99: ("Thunderstorm+Hail", "⛈️"),
}

def wind_direction_label(deg):
    return ["N","NE","E","SE","S","SW","W","NW"][round(deg / 45) % 8]

@st.cache_data(ttl=300)
def geocode_city(city_name):
    try:
        r = requests.get("https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city_name, "count": 10, "language": "en", "format": "json"}, timeout=8)
        r.raise_for_status()
        data = r.json()
        if not data.get("results"):
            return None, "City not found. Try a different spelling."
        seen = set()
        results = []
        for res in data["results"]:
            key = (round(res["latitude"], 1), round(res["longitude"], 1))
            if key in seen:
                continue
            seen.add(key)
            results.append({
                "name": res.get("name", city_name),
                "lat": res["latitude"], "lon": res["longitude"],
                "country": res.get("country", ""),
                "country_code": res.get("country_code", ""),
                "admin1": res.get("admin1", ""),
                "population": res.get("population", 0),
            })
        results.sort(key=lambda x: x["population"] or 0, reverse=True)
        query_lower = city_name.lower().strip()
        exact = [r for r in results if r["name"].lower() == query_lower]
        fuzzy = [r for r in results if r["name"].lower() != query_lower]
        final = (exact + fuzzy) if exact else results
        return final[:5], None
    except Exception as e:
        return None, f"Geocoding error: {e}"

@st.cache_data(ttl=300)
def fetch_weather(lat, lon):
    try:
        r = requests.get("https://api.open-meteo.com/v1/forecast", params={
            "latitude": lat, "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,wind_direction_10m,precipitation",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,uv_index_max",
            "timezone": "auto", "forecast_days": 7,
        }, timeout=8)
        r.raise_for_status()
        return r.json(), None
    except Exception as e:
        return None, f"Weather error: {e}"

@st.cache_data(ttl=3600)
def fetch_country_info(country_code):
    if not country_code:
        return {}
    try:
        r = requests.get(
            f"https://restcountries.com/v3.1/alpha/{country_code.upper()}",
            params={"fields": "name,currencies,timezones,flag,flags,capital"},
            timeout=8,
        )
        if r.status_code == 404:
            return {}
        data = r.json()
        if not data:
            return {}
        c = data[0] if isinstance(data, list) else data
        currencies = c.get("currencies", {})
        cur_str = ", ".join(
            f"{v.get('name','?')} ({v.get('symbol','?')})" for v in currencies.values()
        ) if currencies else "N/A"
        timezones = c.get("timezones", [])
        flag_img = c.get("flags", {}).get("png", "")
        return {
            "currency": cur_str,
            "timezone": timezones[0] if timezones else "N/A",
            "flag": c.get("flag", ""),
            "flag_img": flag_img,
            "capital": c.get("capital", ["N/A"])[0] if c.get("capital") else "N/A",
        }
    except Exception:
        return {}

def build_city_data_from_geo(geo):
    weather, err = fetch_weather(geo["lat"], geo["lon"])
    if err:
        return None, err
    country_info = fetch_country_info(geo.get("country_code", ""))
    cur = weather["current"]
    wmo = cur.get("weather_code", 0)
    desc, icon = WMO_CODES.get(wmo, ("Unknown", "🌡️"))
    return {
        "display_name": geo["name"], "admin1": geo["admin1"], "country": geo["country"],
        "lat": geo["lat"], "lon": geo["lon"],
        "temp": cur.get("temperature_2m"), "feels_like": cur.get("apparent_temperature"),
        "humidity": cur.get("relative_humidity_2m"), "wind_speed": cur.get("wind_speed_10m"),
        "wind_dir": cur.get("wind_direction_10m", 0), "precipitation": cur.get("precipitation", 0),
        "weather_desc": desc, "weather_icon": icon,
        "daily": weather["daily"], "country_info": country_info,
        "fetched_at": datetime.now().strftime("%H:%M"),
    }, None

def build_city_data(city_name):
    results, err = geocode_city(city_name)
    if err:
        return None, err
    return build_city_data_from_geo(results[0])

if "cities" not in st.session_state:
    st.session_state.cities = {}
if "selected_forecast" not in st.session_state:
    st.session_state.selected_forecast = None
if "geo_candidates" not in st.session_state:
    st.session_state.geo_candidates = []
if "pending_city_name" not in st.session_state:
    st.session_state.pending_city_name = ""

MAX_CITIES = 5

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:

    # ── STEP 5: icon-in-pill logo ─────────────────────────────────────────
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:1rem;">
      <div style="
        width:38px;height:38px;
        border-radius:10px;
        background:#eef2ff;
        border:1.5px solid #e0e7ff;
        display:flex;align-items:center;justify-content:center;
        font-size:18px;flex-shrink:0;
      ">🌤</div>
      <div>
        <div style="font-family:'Nunito',sans-serif;font-size:0.95rem;font-weight:800;color:#1e293b;line-height:1.2;">WeatherScope</div>
        <div style="font-size:0.7rem;color:#94a3b8;font-weight:500;margin-top:1px;">Multi-city monitor</div>
      </div>
    </div>
    <hr style="border:none;border-top:1px solid #f1f5f9;margin:0 0 1.25rem;">
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-label">Add city</div>', unsafe_allow_html=True)

    # ── STEP 3: scoped wrapper so only this button gets outlined style ────
    st.markdown('<div class="add-city-btn">', unsafe_allow_html=True)
    with st.form("city_form", clear_on_submit=True):
        city_input = st.text_input("", placeholder="Tokyo, Paris, Dubai…", label_visibility="collapsed")
        submitted = st.form_submit_button("＋ Add city", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if submitted and city_input.strip():
        cname = city_input.strip()
        if len(st.session_state.cities) >= MAX_CITIES:
            st.error(f"Max {MAX_CITIES} cities reached.")
        else:
            with st.spinner(f"Searching {cname}…"):
                results, err = geocode_city(cname)
            if err:
                st.error(err)
            elif len(results) == 1:
                geo = results[0]
                ckey = f"{geo['name']}_{geo['country_code']}".lower().replace(" ", "_")
                if ckey not in st.session_state.cities:
                    with st.spinner("Fetching weather…"):
                        data, err = build_city_data_from_geo(geo)
                    if err:
                        st.error(err)
                    else:
                        st.session_state.cities[ckey] = data
                        st.rerun()
                else:
                    st.warning(f"'{geo['name']}, {geo['country']}' is already tracked.")
            else:
                st.session_state.geo_candidates = results
                st.session_state.pending_city_name = cname
                st.rerun()

    # ── Disambiguation picker ─────────────────────────────────────────────
    if st.session_state.geo_candidates:
        st.markdown(f"""
        <div style="background:#fffbeb;border:1.5px solid #fde68a;border-radius:12px;
             padding:0.8rem 1rem;margin-bottom:0.8rem;font-size:0.82rem;color:#92400e;font-weight:600;">
          Multiple places named <strong>"{st.session_state.pending_city_name}"</strong> found.<br>Which one did you mean?
        </div>
        """, unsafe_allow_html=True)
        for geo in st.session_state.geo_candidates:
            label = f"📍 {geo['name']}"
            if geo['admin1']:
                label += f", {geo['admin1']}"
            label += f" — {geo['country']}"
            if st.button(label, key=f"geo_{geo['lat']}_{geo['lon']}", use_container_width=True):
                ckey = f"{geo['name']}_{geo['country_code']}".lower().replace(" ", "_")
                if ckey not in st.session_state.cities:
                    with st.spinner("Fetching weather…"):
                        data, err = build_city_data_from_geo(geo)
                    if err:
                        st.error(err)
                    else:
                        st.session_state.cities[ckey] = data
                        st.session_state.geo_candidates = []
                        st.session_state.pending_city_name = ""
                        st.rerun()
                else:
                    st.warning("Already tracked.")
        if st.button("✕ Cancel", use_container_width=True):
            st.session_state.geo_candidates = []
            st.session_state.pending_city_name = ""
            st.rerun()

    # ── STEP 4: city count badge + inline Clear All ───────────────────────
    if st.session_state.cities:
        city_count = len(st.session_state.cities)
        count_color = "#ef4444" if city_count >= MAX_CITIES else "#64748b"
        count_bg    = "#fef2f2" if city_count >= MAX_CITIES else "#f1f5f9"
        limit_text  = f"{city_count} / {MAX_CITIES}" if city_count >= MAX_CITIES else f"max {MAX_CITIES}"

        st.markdown(f"""
        <div style="display:flex;align-items:center;margin-top:1.5rem;margin-bottom:0.6rem;">
          <span style="font-size:0.68rem;text-transform:uppercase;letter-spacing:0.12em;
                       color:#94a3b8;font-weight:700;">Tracked</span>
          <span style="
            display:inline-flex;align-items:center;justify-content:center;
            width:18px;height:18px;border-radius:50%;
            background:{count_bg};border:1px solid #e2e8f0;
            font-size:10px;font-weight:700;color:{count_color};margin-left:6px;
          ">{city_count}</span>
          <span style="flex:1;"></span>
          <span style="font-size:0.7rem;color:{count_color};font-weight:600;">{limit_text}</span>
        </div>
        """, unsafe_allow_html=True)

        for ck, cd in st.session_state.cities.items():
            active = "border-color:#6366f1;background:#eef2ff;" if st.session_state.selected_forecast == ck else ""
            flag_img = cd['country_info'].get('flag_img', '')
            flag_html = f'<img src="{flag_img}" style="width:20px;height:14px;object-fit:cover;border-radius:2px;margin-right:4px;vertical-align:middle;">' if flag_img else ''
            st.markdown(f"""
            <div class="sidebar-city-row" style="{active}">
              <div>
                <div class="sidebar-city-name">{flag_html}{cd['display_name']}</div>
                <div style="font-size:0.72rem;color:#64748b;font-weight:600;">{cd['weather_icon']} {cd['weather_desc']}</div>
              </div>
              <div class="sidebar-city-temp">{cd['temp']}°</div>
            </div>
            """, unsafe_allow_html=True)

        # Clear All — narrow column so it doesn't dominate
        st.markdown("<div style='margin-top:0.75rem;'></div>", unsafe_allow_html=True)
        col_clear, _ = st.columns([1, 2])
        with col_clear:
            st.markdown('<div class="clear-all-btn">', unsafe_allow_html=True)
            if st.button("🗑 Clear all", use_container_width=True):
                st.session_state.cities = {}
                st.session_state.selected_forecast = None
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:2.5rem;padding-top:1rem;border-top:1px solid #e2e8f0;
         font-size:0.75rem;color:#64748b;line-height:1.8;font-family:Inter,sans-serif;">
      📡 <strong style="color:#475569;">Data:</strong> Open-Meteo · REST Countries<br>
      🔄 <strong style="color:#475569;">Updates:</strong> Every 5 minutes
    </div>
    """, unsafe_allow_html=True)

# ── Main ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
  <div class="hero-title">Weather <span>Intelligence</span></div>
  <div class="hero-sub">Real-time conditions · 7-day forecasts · Country insights</div>
</div>
""", unsafe_allow_html=True)

if not st.session_state.cities:
    st.markdown("""
    <div style="text-align:center;padding:5rem 2rem;background:#ffffff;border-radius:24px;
         border:2px dashed #e0e7ff;margin-top:1rem;">
      <div style="font-size:4rem;margin-bottom:1rem;">🌍</div>
      <div style="font-family:Nunito,sans-serif;font-size:1.2rem;font-weight:900;
           color:#1e293b;margin-bottom:0.5rem;">No cities tracked yet</div>
      <div style="color:#94a3b8;font-size:0.9rem;">
        Type a city name in the sidebar and press <strong>Enter</strong> or click Add city
      </div>
    </div>
    """, unsafe_allow_html=True)

else:
    tab1, tab2 = st.tabs(["🌡️  Dashboard", "📅  7-Day Forecast"])

    # ── Tab 1: Dashboard ─────────────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">Live Conditions</div>', unsafe_allow_html=True)
        city_keys = list(st.session_state.cities.keys())
        n = len(city_keys)
        cols = st.columns(min(n, 3), gap="large")

        for idx, ckey in enumerate(city_keys):
            cd = st.session_state.cities[ckey]
            ci = cd["country_info"]
            flag_img = ci.get("flag_img", "")
            flag_html = f'<img src="{flag_img}" style="width:22px;height:15px;object-fit:cover;border-radius:3px;margin-right:6px;vertical-align:middle;box-shadow:0 1px 3px rgba(0,0,0,0.15);">' if flag_img else ""
            wind_lbl = wind_direction_label(cd["wind_dir"])
            is_selected = st.session_state.selected_forecast == ckey

            with cols[idx % 3]:
                sel = "border-color:#6366f1;box-shadow:0 0 0 3px rgba(99,102,241,0.15);" if is_selected else ""
                st.markdown(f"""
                <div class="city-card" style="{sel}">
                  <div class="card-top-bar"></div>
                  <div class="city-header">
                    <div>
                      <div class="city-name">{cd['display_name']}</div>
                      <div class="city-sub">{flag_html}{cd['country']} · {cd['admin1']}</div>
                    </div>
                    <div class="weather-icon-big">{cd['weather_icon']}</div>
                  </div>
                  <div class="temp-row">
                    <div class="temp-main">{cd['temp']}</div>
                    <div class="temp-unit">°C</div>
                  </div>
                  <div class="feels-like">Feels like {cd['feels_like']}°C</div>
                  <div class="weather-label">{cd['weather_desc']}</div>
                  <div class="stat-grid">
                    <div class="stat-box">
                      <span class="stat-icon">💧</span>
                      <span class="stat-value">{cd['humidity']}%</span>
                      <span class="stat-label">Humidity</span>
                    </div>
                    <div class="stat-box">
                      <span class="stat-icon">💨</span>
                      <span class="stat-value">{cd['wind_speed']}</span>
                      <span class="stat-label">km/h {wind_lbl}</span>
                    </div>
                    <div class="stat-box">
                      <span class="stat-icon">🌧️</span>
                      <span class="stat-value">{cd['precipitation']}</span>
                      <span class="stat-label">mm Rain</span>
                    </div>
                  </div>
                  <div class="info-row">
                    <div class="info-chip">🏦 {ci.get('currency','N/A')}</div>
                    <div class="info-chip">🕐 {ci.get('timezone','N/A')}</div>
                    <div class="info-chip">🏙️ {ci.get('capital','N/A')}</div>
                  </div>
                  <div class="updated-time">Updated {cd['fetched_at']}</div>
                </div>
                """, unsafe_allow_html=True)

                b1, b2 = st.columns(2, gap="small")
                with b1:
                    label = "✅ Selected" if is_selected else "📈 Select Forecast"
                    if st.button(label, key=f"fc_{ckey}", use_container_width=True):
                        st.session_state.selected_forecast = None if is_selected else ckey
                        st.rerun()
                with b2:
                    if st.button("🗑 Remove", key=f"rm_{ckey}", use_container_width=True):
                        del st.session_state.cities[ckey]
                        if st.session_state.selected_forecast == ckey:
                            st.session_state.selected_forecast = None
                        st.rerun()

        if n > 1:
            st.markdown('<div class="section-header" style="margin-top:2rem;">📊 Side-by-Side Comparison</div>', unsafe_allow_html=True)
            mcols = st.columns(n, gap="medium")
            for idx, (ckey, cd) in enumerate(st.session_state.cities.items()):
                with mcols[idx]:
                    st.metric(
                        label=f"{cd['country_info'].get('flag','')} {cd['display_name']}",
                        value=f"{cd['temp']}°C",
                        delta=f"↑{cd['daily']['temperature_2m_max'][0]}°  ↓{cd['daily']['temperature_2m_min'][0]}°",
                    )

    # ── Tab 2: Forecast ──────────────────────────────────────────────────────
    with tab2:
        if not st.session_state.selected_forecast or st.session_state.selected_forecast not in st.session_state.cities:
            st.markdown('<div class="section-header">Select a City to Forecast</div>', unsafe_allow_html=True)
            city_names = {ck: cd["display_name"] for ck, cd in st.session_state.cities.items()}
            pick_cols = st.columns(min(len(city_names), 5), gap="medium")
            for idx, (ck, cname) in enumerate(city_names.items()):
                with pick_cols[idx % 5]:
                    cd = st.session_state.cities[ck]
                    ci = cd["country_info"]
                    flag = ci.get("flag", "")
                    if st.button(f"{flag} {cname}\n{cd['weather_icon']} {cd['temp']}°C",
                                 key=f"pick_{ck}", use_container_width=True):
                        st.session_state.selected_forecast = ck
                        st.rerun()
        else:
            ckey = st.session_state.selected_forecast
            cd = st.session_state.cities[ckey]
            daily = cd["daily"]
            flag = cd["country_info"].get("flag", "")

            switcher_cols = st.columns(len(st.session_state.cities) + 1, gap="small")
            for idx, (ck, c) in enumerate(st.session_state.cities.items()):
                with switcher_cols[idx]:
                    if st.button(
                        f"{c['country_info'].get('flag','')} {c['display_name']}",
                        key=f"sw_{ck}", use_container_width=True
                    ):
                        st.session_state.selected_forecast = ck
                        st.rerun()

            st.markdown(f'<div class="section-header" style="margin-top:1.5rem;">📅 7-Day Forecast — {flag} {cd["display_name"]}</div>', unsafe_allow_html=True)

            dates   = [datetime.strptime(d, "%Y-%m-%d").strftime("%a %d") for d in daily["time"]]
            t_max   = daily["temperature_2m_max"]
            t_min   = daily["temperature_2m_min"]
            precip  = daily["precipitation_sum"]
            wind_max = daily["wind_speed_10m_max"]
            uv      = daily["uv_index_max"]
            wmo_icons = [WMO_CODES.get(wc, ("", "🌡️"))[1] for wc in daily["weather_code"]]

            fig = make_subplots(
                rows=2, cols=1,
                row_heights=[0.58, 0.42],
                vertical_spacing=0.22,
                subplot_titles=(" ", " "),
            )

            fig.add_trace(go.Scatter(
                x=dates, y=t_max, name="Max Temp",
                line=dict(color="#6366f1", width=3.5),
                mode="lines+markers+text",
                text=[f"<b>{v}°</b>" for v in t_max],
                textposition="top center",
                textfont=dict(color="#4f46e5", size=13, family="Nunito"),
                marker=dict(size=11, color="#6366f1", line=dict(color="#fff", width=2.5)),
            ), row=1, col=1)

            fig.add_trace(go.Scatter(
                x=dates, y=t_min, name="Min Temp",
                line=dict(color="#a78bfa", width=2.5, dash="dot"),
                mode="lines+markers+text",
                text=[f"<b>{v}°</b>" for v in t_min],
                textposition="bottom center",
                textfont=dict(color="#7c3aed", size=13, family="Nunito"),
                marker=dict(size=11, color="#a78bfa", line=dict(color="#fff", width=2.5)),
                fill="tonexty",
                fillcolor="rgba(99,102,241,0.18)",
            ), row=1, col=1)

            fig.add_trace(go.Bar(
                x=dates, y=precip, name="Rain (mm)",
                marker=dict(color="rgba(14,165,233,0.8)", line=dict(color="#0ea5e9", width=1.5)),
                width=0.45,
            ), row=2, col=1)

            fig.add_trace(go.Scatter(
                x=dates, y=wind_max, name="Wind (km/h)",
                line=dict(color="#f43f5e", width=3),
                mode="lines+markers",
                marker=dict(size=9, color="#f43f5e", line=dict(color="#fff", width=2.5)),
                yaxis="y3",
            ), row=2, col=1)

            fig.add_annotation(
                text="<b>🌡 Temperature Range</b>   <span style='color:#6366f1'>● Max</span>   <span style='color:#a78bfa'>● Min</span>",
                xref="paper", yref="paper", x=0, y=1.03,
                xanchor="left", yanchor="bottom", showarrow=False,
                font=dict(size=14, color="#1e293b", family="Nunito"),
            )
            fig.add_annotation(
                text="<b>🌧 Precipitation & 💨 Wind</b>   <span style='color:#0ea5e9'>▌ Rain (mm)</span>   <span style='color:#f43f5e'>━ Wind (km/h)</span>",
                xref="paper", yref="paper", x=0, y=0.40,
                xanchor="left", yanchor="bottom", showarrow=False,
                font=dict(size=14, color="#1e293b", family="Nunito"),
            )

            spread = max(t_max) - min(t_min)
            y_top  = max(t_max) + spread * 0.20
            for i, (date, icon) in enumerate(zip(dates, wmo_icons)):
                fig.add_annotation(
                    x=date, y=y_top, text=icon, showarrow=False,
                    font=dict(size=24), row=1, col=1,
                )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="#f8faff",
                showlegend=False,
                margin=dict(l=20, r=80, t=90, b=40),
                height=650,
                yaxis=dict(
                    gridcolor="#e8eeff", zerolinecolor="#e8eeff",
                    tickfont=dict(color="#475569", family="Nunito", size=12),
                    ticksuffix="°",
                    range=[min(t_min) - spread * 0.35, max(t_max) + spread * 0.30],
                ),
                yaxis2=dict(
                    gridcolor="#e8eeff", zerolinecolor="#e8eeff",
                    tickfont=dict(color="#0ea5e9", family="Nunito", size=12),
                    ticksuffix=" mm", rangemode="tozero",
                ),
                yaxis3=dict(
                    overlaying="y2", side="right", showgrid=False,
                    tickfont=dict(color="#f43f5e", family="Nunito", size=12),
                    title=dict(text="Wind km/h", font=dict(color="#f43f5e", size=12)),
                    rangemode="tozero",
                ),
                xaxis=dict(
                    gridcolor="#e8eeff", zerolinecolor="#e8eeff",
                    tickfont=dict(family="Nunito", size=13, color="#334155"),
                    showline=True, linecolor="#e0e7ff", linewidth=2,
                ),
                xaxis2=dict(
                    gridcolor="#e8eeff", zerolinecolor="#e8eeff",
                    tickfont=dict(family="Nunito", size=13, color="#334155"),
                    showline=True, linecolor="#e0e7ff", linewidth=2,
                ),
            )

            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

            st.markdown("<div style='margin-top:0.5rem;margin-bottom:0.6rem;font-family:Nunito,sans-serif;font-size:0.78rem;font-weight:700;color:#94a3b8;text-transform:uppercase;letter-spacing:0.08em;'>☀️ UV Index</div>", unsafe_allow_html=True)
            uv_cols = st.columns(7, gap="small")
            for i, (date, uv_val) in enumerate(zip(dates, uv)):
                with uv_cols[i]:
                    uv_r   = round(uv_val)
                    color  = "#16a34a" if uv_r < 3 else "#d97706" if uv_r < 6 else "#dc2626"
                    bg     = "#f0fdf4" if uv_r < 3 else "#fffbeb" if uv_r < 6 else "#fef2f2"
                    border = "#bbf7d0" if uv_r < 3 else "#fde68a" if uv_r < 6 else "#fecaca"
                    st.markdown(f"""
                    <div style="background:{bg};border:1.5px solid {border};border-radius:16px;
                         padding:0.8rem 0.3rem;text-align:center;">
                      <div style="font-size:0.68rem;color:#94a3b8;font-weight:700;
                           text-transform:uppercase;margin-bottom:4px;">{date}</div>
                      <div style="font-size:1.5rem;line-height:1;margin-bottom:4px;">{wmo_icons[i]}</div>
                      <div style="font-family:Nunito,sans-serif;font-size:0.95rem;
                           font-weight:900;color:{color};">UV {uv_r}</div>
                    </div>
                    """, unsafe_allow_html=True)