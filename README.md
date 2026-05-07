# 💸 Personal Expense Analyzer

A powerful and interactive web application built with Streamlit to help you track, visualize, and analyze your personal financial data. Upload your expense history, discover your spending patterns, get smart insights, and even predict your future expenses using Machine Learning!

## ✨ Features

- **📊 Data Visualization:**
  - **Interactive 3D Animated Explorer:** View your spending across categories over time in a stunning 3D animation.
  - **Category Breakdown:** A dynamic pie chart to see exactly where your money is going.
  - **Time Series Trend:** A line graph to track your daily expenses over time.
- **💡 Smart Insights:**
  - Compares your current month's spending to the previous month.
  - **🚨 Overexpense Warning:** Alerts you if spending in a specific category increases by more than 20%.
  - **✨ Smart Expense:** Congratulates you if you manage to save more than 10% in a category.
- **🔮 Future Expense Prediction:**
  - Uses Linear Regression (`scikit-learn`) to analyze your historical monthly totals and predict your next month's spending.

## 🛠️ Installation

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/SanviScript/Personal-Finance-Analyzer.git
   cd Personal-Finance-Analyzer
   ```

2. **Install the required dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

1. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

2. **Upload your Data:**
   - The app will open in your browser.
   - Use the sidebar to upload your expense data in **CSV** or **Excel (.xlsx)** format.

3. **Data Format Requirements:**
   Your uploaded file must contain the following columns:
   - `Date`: Date of the expense (e.g., 2023-10-01)
   - `Category`: Type of expense (e.g., Food, Transport, Rent)
   - `Amount`: The cost (numeric value)
   *(Any other columns in your file will be ignored but are allowed.)*

## 📁 Included Files
- `app.py`: The main Streamlit application script.
- `requirements.txt`: The list of Python packages needed to run the app.
- `generate_sample.py`: A script to generate sample data for testing.
- `sample_data.csv`: A ready-to-use sample dataset to test the app features.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute.

## 📝 License
This project is open-source and available under the MIT License.
