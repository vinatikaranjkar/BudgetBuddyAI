# BudgetBuddyAI
# 💰 BudgetBuddy AI – Personal Finance Coach

## 📌 Project Overview

BudgetBuddy AI is an AI-powered personal finance assistant that helps users track expenses, analyze spending patterns, manage budgets, and improve saving habits.

Users can enter expenses in simple natural language, and the AI automatically extracts the amount and category.

Examples:

- "Spent ₹250 on pizza"
- "Paid ₹1200 electricity bill"
- "Spent ₹500 on movie tickets"

The system stores expenses, updates the dashboard, analyzes spending behavior, and provides financial recommendations.

---

# 🎯 Objective

Many students and young professionals spend money without tracking their expenses. This makes it difficult to manage budgets and achieve financial goals.

BudgetBuddy AI helps users:

- Track daily expenses
- Understand spending patterns
- Identify overspending areas
- Create budgets
- Plan savings goals
- Improve financial health

---

# ✨ Features

## 1. 📝 Natural Language Expense Entry

Users can enter expenses in normal sentences.

Examples:

```
Spent 3000 for shopping
Spent 250 on pizza
Paid 1200 electricity bill
Spent 500 on movie tickets
```

The AI automatically detects:

- Expense amount
- Expense category

No manual category selection is required.

---

# 2. 🤖 Automatic Expense Categorization

The system automatically classifies expenses into:

- 🍕 Food
- 🚕 Travel
- 🛒 Shopping
- 💡 Bills
- 🎬 Entertainment
- 🏥 Health
- 📦 Others

---

# 3. 📊 Monthly Spending Dashboard

The dashboard displays:

### Financial Summary

- Total Monthly Income
- Total Expenses
- Remaining Balance

### Visual Analytics

- Category-wise spending
- Expense distribution pie chart
- Spending trend charts

The dashboard updates automatically whenever a new expense is added.

---

# 4. ⚠ Overspending Analysis

BudgetBuddy AI analyzes user spending patterns and identifies high spending categories.

Example:

```
You spent 38% of your income on Food.
```

This helps users control unnecessary expenses.

---

# 5. 📋 AI Budget Recommendation

The system recommends a monthly budget based on income.

Example:

```
Food: ₹4000
Travel: ₹2000
Shopping: ₹1500
Bills: ₹5000
Savings: ₹6000
```

It helps users manage money effectively.

---

# 6. 🎯 Savings Goal Planner

Users can create financial goals.

Example:

```
Goal:
Buy Laptop

Amount:
₹50000

Duration:
5 Months
```

The system calculates:

- Monthly savings required
- Goal feasibility
- Suggested spending reduction

---

# 7. 🏆 Financial Health Score

BudgetBuddy AI generates a financial score out of 100.

The score is calculated using:

- Savings rate
- Expense patterns
- Budget management

Example:

```
Financial Health Score: 82/100
```

It also provides suggestions for improvement.

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Programming |
| Streamlit | Web Application Interface |
| Gemini API | AI Expense Analysis |
| Pandas | Data Processing |
| Plotly | Data Visualization |
| CSV Storage | Expense Database |
| python-dotenv | API Key Management |

---

# 📂 Project Structure

```
BudgetBuddy_AI/

│
├── app.py
│   Main Streamlit application
│
├── expense_parser.py
│   AI expense extraction and categorization
│
├── finance_utils.py
│   Financial calculations and analysis
│
├── requirements.txt
│
├── .env
│   Gemini API Key
│
└── data/
    └── expenses.csv
```

---

# ⚙ Installation and Setup

## Step 1: Clone Repository

```
git clone <repository-url>
```

Move into the project folder:

```
cd BudgetBuddy_AI
```

---

## Step 2: Install Required Libraries

Run:

```
pip install -r requirements.txt
```

---

## Step 3: Configure Gemini API

Create a `.env` file.

Add your Gemini API key:

```
GEMINI_API_KEY=your_api_key_here
```

---

## Step 4: Run Application

Start Streamlit:

```
streamlit run app.py
```

The application will open in your browser.

---

# 🔄 System Workflow

```
User enters expense
        |
        ↓
Streamlit Interface
        |
        ↓
Expense Parser
        |
        ↓
Gemini AI Category Detection
        |
        ↓
Amount Extraction
        |
        ↓
CSV Storage
        |
        ↓
Financial Analysis
        |
        ↓
Dashboard & Recommendations
```

---

# 🏗 High-Level Architecture

```
                 User
                  |
                  |
          Expense Input
                  |
                  ↓
          Streamlit UI
                  |
                  ↓
        Expense Processing
                  |
        -------------------
        |                 |
     Amount          Category
        |                 |
        -------------------
                  |
                  ↓
            CSV Storage
                  |
                  ↓
          Finance Utilities
                  |
                  ↓
     Dashboard & AI Insights
```

---

# 📈 Future Enhancements

- User authentication
- Database integration
- Voice-based expense entry
- Mobile application
- Expense prediction using Machine Learning
- Monthly financial reports
- Advanced AI financial assistant

---

# 👩‍💻 Author

**BudgetBuddy AI**

Developed using:

- Python
- Streamlit
- Gemini AI
- Pandas
- Plotly

---

# 📜 License

This project is developed for educational purposes.
