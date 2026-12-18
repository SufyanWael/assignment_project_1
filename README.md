 ☕ assignment_project_1

 Cafe Sales Data Cleaning & Analysis

 📌 Project Overview
This project focuses on cleaning and analyzing a cafe sales dataset using Python.

The dataset contains missing values, duplicate records, and inconsistent data. The goal is to clean the data, handle errors, and generate visualizations to better understand cafe sales performance.

 🛠️ Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn

 📂 Project Structure

```text
assignment_project_1/
│
├── charts/
│   ├── monthly_sales.png
│   ├── payment_methods.png
│   ├── sales_by_product.png
│   └── spending_distribution.png
│
├── before_cafe_sales.csv
├── after_cafe_sales.csv
└── main.py
```

 🧹 Data Cleaning Process

The project performs the following operations:

- Removes leading and trailing spaces.
- Handles invalid values such as `ERROR` and `UNKNOWN`.
- Converts numeric columns into appropriate data types.
- Converts transaction dates into datetime format.
- Identifies and removes duplicate records.
- Handles missing values.
- Recovers missing values using available transaction information.
- Saves the cleaned dataset as a new CSV file.

 📊 Data Visualization

The project generates four visualizations:

1. **Monthly Sales:** Shows sales trends over time.
2. **Sales by Product:** Compares total sales across products.
3. **Payment Methods:** Shows the number of transactions by payment method.
4. **Spending Distribution:** Displays the distribution of transaction amounts.

 🚀 How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd assignment_project_1
```

3. Install the required libraries:

```bash
pip install pandas matplotlib seaborn
```

4. Run the Python script:

```bash
python main.py
```

**Note:** Make sure `before_cafe_sales.csv` is in the same directory as `main.py`.

 🎯 Project Objectives

- Practice data cleaning techniques.
- Handle missing and inconsistent data.
- Work with Pandas for data manipulation.
- Create meaningful visualizations.
- Improve practical Python and data analysis skills.

---

**Project Type:** Data Cleaning & Exploratory Data Analysis  
**Language:** Python
