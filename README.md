# Open Data ETL Project — Berlin Weather (Open-Meteo API)

This project performs a simple ETL workflow (Extract → Transform → Load) using **Open-Meteo API**.  
The output is a cleaned CSV file with hourly weather data that can be used for dashboards or further analysis.

---

## 📌 Data Source

Open-Meteo API (no key required):  
https://open-meteo.com/

Hourly weather data for Berlin, Germany, including:
- Temperature (`temperature_2m`)  
- Wind speed (`windspeed_10m`)

---

## 📁 Project Structure
```
ETLProject/
├── data/
│   ├── raw/
│   │   └── raw_weather.csv
│   └── processed/
│       └── output.csv
├── src/
│   └── main.py
├── README.md
├── requirements.txt
└── .gitignore
```
---

## 🚀 How to Run the Project

### 1. Install dependencies

```bash
pip install -r requirements.txt
```
### 2. Run the ETL script
```bash
python -m src.main
```
After running, two files will be created:
	•	data/raw/raw_weather.csv — raw extracted data
	•	data/processed/output.csv — cleaned and transformed data

⸻

🔧 ETL Steps

Extract
	•	Fetch hourly weather data from Open-Meteo API
	•	Convert JSON into a DataFrame
	•	Save raw CSV

Transform
	•	Convert time column to datetime
	•	Filter daytime hours (08:00–20:00)
	•	Add new column feels_like (temperature adjusted for wind)
	•	Remove empty columns for clean output

Load
	•	Save the cleaned DataFrame to data/processed/output.csv

⸻

📊 Example Output (first rows)

time	temperature_2m	windspeed_10m	feels_like
2025-12-11 08:00:00	3.2	5.0	2.7
2025-12-11 09:00:00	3.5	4.8	3.02
2025-12-11 10:00:00	4.0	4.5	3.55

(Values may vary based on real-time API data.)

⸻

🧰 Requirements

pandas==2.3.3
requests==2.32.5


⸻

📎 Notes
	•	API is fully public and requires no authentication
	•	Files are safe to commit to GitHub
	•	ETL pipeline is reusable and can be adapted to other locations or parameters

---
