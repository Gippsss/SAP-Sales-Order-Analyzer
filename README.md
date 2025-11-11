# 🧾 SAP Sales Order Analyzer

A Flask-based web application designed to **analyze SAP Sales Order data** efficiently and visually.  
It automates **data cleaning, filtering, and trend visualization**, providing business teams with actionable insights into customer orders, regional sales performance, and revenue trends.

---

## 🖥️ Project Overview

The **SAP Sales Order Analyzer** helps organizations simplify large-scale sales data analysis.  
It allows users to:
- Upload `.csv` sales order files.
- Parse and clean raw SAP data using **Pandas**.
- Filter data dynamically by **Region**, **Customer**, or **Material**.
- Visualize sales KPIs and trends with **Matplotlib** charts.
- Download filtered results for reporting.

---

## 🧰 Tech Stack

| Category | Technologies Used |
|-----------|------------------|
| **Frontend** | HTML5, CSS3, Bootstrap, JavaScript |
| **Backend** | Python, Flask |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib |
| **Database (optional)** | SQLite / PostgreSQL |
| **Version Control** | Git, GitHub |

---

## 🧩 Features

✅ Upload and parse **SAP Sales Order CSV files**  
✅ Automatic **data cleaning and preprocessing**  
✅ Dynamic **filtering** (by Region, Date Range, Customer, Material)  
✅ Real-time **KPI summary dashboard**  
✅ Visual insights:
- Sales over time (line chart)
- Top 5 customers (bar chart)
- Regional sales distribution (pie chart)
✅ **Download filtered results** as CSV  
✅ Clean and responsive UI built with **Bootstrap**  
✅ Modular, maintainable codebase with separate logic for routes, processing, and visualization

---

## 🏗️ Project Structure

sap-sales-order-analyzer/
│
├── app.py # Flask app entry point
├── data_processing.py # Handles Pandas data parsing & cleaning
├── visualizations.py # Matplotlib charts generation
├── requirements.txt # Dependencies
│
├── templates/
│ ├── index.html # Upload page
│ ├── dashboard.html # Visualization dashboard
│
├── static/
│ ├── css/
│ ├── js/
│ └── images/
│
└── uploads/ # Temporary storage for uploaded files


---

## 🚀 Installation & Setup

### 1️⃣ Clone this repository
```bash
git clone https://github.com/Gippsss/SAP-Sales-Order-Analyzer.git
cd SAP-Sales-Order-Analyzer
```
2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the Flask server
python app.py

4️⃣ Open in your browser
http://127.0.0.1:5000/

📊 Screenshot
🏠 Home Page
<img width="1905" height="1124" alt="Screenshot 2025-11-11 204928" src="https://github.com/user-attachments/assets/51e22c3c-a983-4327-8700-f6e8b9b212a0" />
<img width="1066" height="888" alt="Screenshot 2025-11-11 205214" src="https://github.com/user-attachments/assets/fdd116c0-66d0-412f-a7c5-53c2077ab15f" />

🧠 How It Works

User uploads a .csv file exported from SAP containing columns like:
SalesOrderID, CustomerName, Region, Material, OrderDate, NetValue, etc.

The app cleans missing data, formats dates, and standardizes numeric columns.

KPIs such as Total Sales, Top Customers, and Average Order Value are computed.

Matplotlib generates interactive sales visualizations.

User can download filtered datasets for reporting.

🧮 Example Use Cases

Regional performance tracking for quarterly reviews

Customer segmentation based on order frequency

Identifying high-revenue products

Automating repetitive SAP report generation tasks

🧑‍💻 Author

Sayala Guru Preethika

📍 Hyderabad, India

💼 B.Tech – Computer Science (Cybersecurity)

🔗 LinkedIn

🐙 GitHub

📜 License

This project is licensed under the MIT License.

Feedback & Contributions

Pull requests and suggestions are welcome!
If you find an issue or want to add features, feel free to open a PR or raise an issue.

⭐ Don’t forget to star this repository if you found it useful!

