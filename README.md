# 🚀 Crypto ETL Pipeline & Analytics Dashboard

An end-to-end Data Engineering and Analytics project built for a Hackathon assignment. This repository implements a modular **ETL (Extract, Transform, Load) pipeline** to fetch cryptocurrency market data, process and store it in a database, perform analytical insights, and visualize trends via an interactive dashboard.

---

## 📁 Project Structure

```text
Hackyhon_Crypto_Assigment/
├── extract.py          # Fetches raw cryptocurrency data from external APIs
├── transform.py        # Cleans, normalizes, and structures the extracted data
├── load.py             # Handles loading transformed data into the target database
├── database.py         # Database connection, schema setup, and query helpers
├── etl_pipeline.py     # Main orchestrator script that runs the full ETL workflow
├── analysis.py         # Performs data analysis, metrics calculation, and trend insights
├── dashboard.py        # Interactive dashboard (e.g., Streamlit) for visualizing crypto data
└── requirements.txt    # Python dependencies required to run the project
```

---

## ⚙️ Features

- **Automated ETL Workflow:** Modular extraction, transformation, and loading orchestrated via `etl_pipeline.py`.
- **Database Integration:** Structured storage and querying managed through `database.py` and `load.py`.
- **Market Analytics:** Exploratory data analysis and key performance metrics computed in `analysis.py`.
- **Interactive Dashboard:** Visual representation of cryptocurrency prices, trends, and insights in `dashboard.py`.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Hackyhon_Crypto_Assigment
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

1. **Run the ETL Pipeline:**
   Execute the main pipeline script to extract, transform, and load the latest cryptocurrency data into the database:
   ```bash
   python etl_pipeline.py
   ```

2. **Run Data Analysis (Optional):**
   Generate summary statistics or analytical outputs:
   ```bash
   python analysis.py
   ```

3. **Launch the Dashboard:**
   Start the interactive dashboard to view the charts and metrics *(update command if using Dash/Flask instead of Streamlit)*:
   ```bash
   streamlit run dashboard.py
   ```

---

## 👤 Author

- **Muhammad Muneeb** — [@Muhammad-Muneeb-Ai](https://github.com/Muhammad-Muneeb-Ai)
