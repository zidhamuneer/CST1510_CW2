# CST1510 Data App
The CST1510 Data App is made using Streamlit. It helps users view, search, sort and manage data easily. Users can also create an account and log in, view charts and graphs, manage data in the database, and use the Ask AI feature to ask questions about the dataset.

**Live app:**

https://cst1510cw2-hyduertgvq5ra6s5gdxd6w.streamlit.app/

The app is deployed on Streamlit Community Cloud Click the link above to use it.

**Data:** COVID-19 by country from disease.sh

https://disease.sh/v3/covid-19/countries

## How to Run the App

First, install the required packages:

```bash
python -m pip install -r requirements.txt
```

Download the data:

```bash
python fetch_data.py
```

Load the data into the database:

```bash
python load_data.py
```

Start the application:

```bash
python -m streamlit run main.py
```

To use Ask AI, add your Groq API key to `.streamlit/secrets.toml`. Keep this file private and never upload it.

## Project Files

| File | Purpose |
|---|---|
| `fetch_data.py` | Gets data from the API |
| `load_data.py` | Loads data into the database |
| `main.py` | Starts the app |
| `pages/` | Contains the app pages |
| `app_model/` | Contains the Python code |
| `tests/` | Contains test files |
