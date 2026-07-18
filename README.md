# 📊 CSV Insight Pro

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)

> **A Python-based data analysis tool that automates Exploratory Data Analysis (EDA) for CSV datasets.**

CSV Insight Pro helps users quickly understand their data by generating dataset summaries, identifying missing values, detecting duplicate records, creating statistical reports, and visualizing insights through charts.

---

## ✨ Features

- 📂 Analyze CSV datasets through an interactive menu
- 📊 Generate a comprehensive dataset overview
- 📝 Display column names, data types, and memory usage
- 🔍 Detect and summarize missing values
- 📑 Identify duplicate records
- 📈 Generate descriptive statistics for numerical columns
- 📄 Automatically create a detailed analysis report
- 📉 Visualize missing values using bar charts
- 🔥 Generate correlation heatmaps for numerical features
- 🧩 Built with a modular and maintainable Python architecture

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Version Control | Git & GitHub |

---

## 📋 Requirements

Before running the project, ensure you have:

- Python 3.10 or later
- pip (Python package manager)

All required Python libraries can be installed using:

```bash
pip install -r requirements.txt
```

---

## 📂 Project Structure

```text
CSV-Insight-Pro/
│
├── images/
│   ├── terminal1.png
│   ├── terminal2.png
│   ├── missing_values.png
│   └── correlation_heatmap.png
│
├── sample_data/
│   ├── House_Prediction.csv
│   └── Iris.csv
│
├── analyzer.py
├── visualization.py
├── report.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Follow these steps to run the project locally:

### 1. Clone the repository

```bash
git clone https://github.com/ikalra858-cell/CSV-Insight-Pro.git
```

### 2. Navigate to the project directory

```bash
cd CSV-Insight-Pro
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

---

## 🚀 How to Use

1. Run the application using:

```bash
python main.py
```

2. Select one of the available datasets from the menu.
3. (Optional) Add your own CSV file to the `sample_data` folder to analyze it.
4. View the dataset overview and analysis in the terminal.
5. Check the generated report inside the `reports` folder.
6. View the generated visualizations inside the `charts` folder.

---


## 📸 Project Preview

These screenshots demonstrate the application's terminal interface and the visualizations generated during data analysis.

### 🖥️ Terminal Output

![Terminal Output](images/terminal1.png)

---

### 📉 Missing Value Analysis

![Missing Value Analysis](images/missing_values.png)

---

### 🔥 Correlation Heatmap

![Correlation Heatmap](images/correlation_heatmap.png)


---

## 📋 Sample Output

After analyzing a dataset, the application automatically generates:

- 📄 `reports/analysis_report.txt`
- 📊 `charts/missing_values.png`
- 🔥 `charts/correlation_heatmap.png`

These outputs help users quickly understand the quality and structure of their datasets.

---

## 💡 Concepts & Skills Demonstrated

This project demonstrates practical experience with:

- Python Programming
- Data Analysis with Pandas
- Data Visualization using Matplotlib & Seaborn
- Exploratory Data Analysis (EDA)
- File Handling
- Report Generation
- Modular Project Design
- Git & GitHub

---

## 🚀 Future Enhancements

Planned improvements for future versions include:

- 📄 Export analysis reports as PDF
- 📊 Support Excel (`.xlsx`) datasets
- 🌐 Build an interactive dashboard using Streamlit
- 🧹 Provide automated data cleaning recommendations
- ⚡ Add command-line arguments for batch processing
- 📈 Generate additional visualizations for deeper insights

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you'd like to improve this project, feel free to fork the repository and submit a pull request.

---

## 👩‍💻 Author

**Isha Kalra**  
Aspiring AI & Machine Learning Engineer

I'm passionate about building practical Python, Machine Learning, and Data Analytics projects while continuously improving my software engineering skills.

- 🔗 **GitHub:** https://github.com/ikalra858-cell
- 💼 **LinkedIn:** www.linkedin.com/in/ishakalra1403

---

⭐ If you found this project useful, consider giving it a star!

---

Made with ❤️ using Python.

