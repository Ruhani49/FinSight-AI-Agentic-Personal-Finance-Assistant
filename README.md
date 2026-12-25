# 💰 FinSight AI – Agentic Personal Finance Assistant

**Turning financial data into intelligent decisions.**

FinSight AI is an Agentic AI-powered personal finance assistant built using Python, Pandas, LangChain, Streamlit, and Google Gemini.

It helps users understand their financial activity by analyzing income, expenses, investments, and spending patterns. Users can upload transaction data in CSV format and ask questions in natural language. The AI agent selects relevant financial tools, performs data-driven calculations, and provides clear financial insights.

---

## ✨ Key Features

- **Financial Dashboard:** View total income, consumption expenses, investment contributions, total outflow, and net cash flow.
- **AI Financial Assistant:** Ask questions about your financial data using natural language.
- **Agentic AI Workflow:** The Gemini-powered agent selects and uses Python tools to answer financial questions.
- **Spending Analysis:** Identify major spending categories and understand where your money goes.
- **Transaction Explorer:** Search and analyze transactions by category and description.
- **Savings Recommendations:** Get suggestions based on your spending patterns.
- **Expense Forecasting:** Estimate upcoming expenses using historical spending trends.
- **Data Visualization:** Explore financial patterns through charts and graphs.
- **CSV Support:** Upload transaction datasets or use the included sample dataset.

---

## 🤖 How the AI Agent Works

FinSight AI follows an agent-based workflow:

1. **User Query:** The user asks a financial question in plain English.
2. **Understanding:** Google Gemini interprets the question.
3. **Tool Selection:** The AI agent selects the appropriate Python financial tool.
4. **Data Processing:** The selected tool analyzes transaction data using Pandas.
5. **Response Generation:** The agent explains the calculated results in natural language.

This approach combines the reasoning capabilities of an LLM with Python-based calculations to provide more reliable financial analysis.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Transaction processing and financial analysis |
| NumPy | Numerical operations |
| Matplotlib | Financial charts and visualization |
| Streamlit | Interactive web dashboard |
| LangChain | Agent creation and tool integration |
| Google Gemini API | Natural-language understanding and AI insights |
| FPDF | PDF report generation |

---

## 📂 Project Structure

```text
FinSight-AI/
│
├── app.py
│   └── Streamlit application and dashboard
│
├── agent.py
│   └── Gemini-powered AI agent and forecasting logic
│
├── tools.py
│   └── Financial analysis tools used by the AI agent
│
├── prompt.py
│   └── AI agent instructions and financial guidelines
│
├── preprocess.py
│   └── Transaction data preprocessing
│
├── utils.py
│   └── Supporting functions and report generation
│
├── requirements.txt
│   └── Required Python dependencies
│
├── finpilot_realistic_transactions_2026.csv
│   └── Sample financial transaction dataset
│
├── improve_dataset.py
│   └── Dataset preparation script
│
├── .gitignore
│   └── Files excluded from Git tracking
│
└── README.md
    └── Project documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.14.7
- Google Gemini API key
- Git

### 2. Clone the Repository

```bash
git clone https://github.com/Ruhani49/FinSight-AI-Agentic-Personal-Finance-Assistant.git
cd FinSight-AI-Agentic-Personal-Finance-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Google Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

---

## 💬 Example Questions

You can interact with the AI assistant using questions such as:

- What is my total income and total expenditure?
- Which category has the highest spending?
- Show me my five largest expenses.
- How much did I spend on shopping?
- What was my net cash flow in August?
- How much have I invested through monthly contributions?
- Give me suggestions to improve my savings.
- Forecast my upcoming monthly expenses.

---

## 📊 Sample Dataset

The project includes a realistic sample transaction dataset containing:

- Income transactions
- Everyday expenses
- Housing and utility payments
- Shopping and travel expenses
- Healthcare expenses
- Savings and investment contributions

The dataset can be used to explore the dashboard and test the AI assistant without uploading personal financial records.

---

## 🔐 Data Privacy

- API credentials are stored locally in a `.env` file.
- The `.env` file is excluded from Git tracking.
- Users can test the application with the included sample dataset.
- Avoid uploading sensitive banking information to untrusted environments.

---

## 🎯 Project Objective

FinSight AI demonstrates how Agentic AI can work with Python-based data analysis tools to transform raw financial transaction data into meaningful insights.

The project combines LLM-powered interaction, tool selection, statistical analysis, and interactive visualization in one application.

---

**Built with Python, Pandas, LangChain, Google Gemini, and Streamlit.**