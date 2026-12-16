# Eduardo Salgado-Liceaga | Interactive CV

[GitHub](https://github.com/edu-sal) · [LinkedIn](https://linkedin.com/in/edu-sal) · [Résumé (PDF)](https://github.com/edu-sal/edu-sal/blob/main/Eduardo_Salgado_Liceaga_Resume.pdf)

Hi, I’m Eduardo Salgado-Liceaga. I’m a senior studying statistics at American University, specializing in applied statistics and minoring in mathematics.

I use Python to analyze data and build dashboards. I’ve worked with machine learning and deep learning models. When I use AI to help write code, I check the results against the data I’m given.

In my undergraduate research, I study how bias in decision systems affects evaluation metrics and whether constrained optimization can reduce that bias while maintaining similar performance.

I’d like to connect with production planners, inventory managers, data analysts, and operations research analysts. I’m especially interested in how they spot unusual patterns in their data and decide what to produce when capacity is limited.

## Costos at Curfimex

**Data Science Intern · May 2026 – Aug 2026**

- Designed Costos, a Python and Dash dashboard for comparing monthly manufacturing costs.
- Compared total spending and cost per kilogram across production batches.
- Verified dashboard calculations and refined prompts for Codex, the primary coding assistant.
- Analyzed manufacturing costs with Pareto (80/20) charts in Plotly and presented findings to stakeholders.
- Use Python to analyze monthly costs from Excel files the team provides and flag incomplete reporting periods.

### Try the synthetic demo

The [Costos demo](https://github.com/edu-sal/costos-dashboard) uses only synthetic data and has no connection to company systems. Pick a fictional batch, export its expenses to Excel and check the cost per kilogram. The calculation counts the batch’s weight once, even when its expenses span several rows.

![Costos monthly overview with synthetic data](https://raw.githubusercontent.com/edu-sal/costos-dashboard/main/assets/screenshots/overview.png)

## AI Project in Production Planning

**Jan 2027 · Undergraduate proposal**

I proposed an undergraduate project in the Department of Information Technology and Analytics at American University’s Kogod School of Business. When demand exceeds weekly packaging capacity, is it worth producing early and paying to hold extra inventory to prevent delays?

I would use SQLite to compare inventory costs and delivery delays across three packaging schedules for three products sharing one line over 50 weeks. SQL queries would flag orders outside their scheduled windows and weeks when production would exceed capacity limits. Semantic similarity search in a vector database could surface notes on similar delays.

## Team projects

**FoodBridge.** At George Hacks, I worked with two software engineering teammates on the product concept and pitch for an AI-assisted meal planner. I answered judges' questions about multiple users and changes in grocery prices. My teammates developed the software. Our team earned the **United Nations & FAO Problem Statement Winner** award.

[FoodBridge team repository](https://github.com/damianleng/food-bridge) · [Hackathon submission](https://devpost.com/software/food-bridge-isqzu0)

**Goldman Sachs Case Competition.** I led a five-person student team evaluating a fictional university's endowment options. We compared alternatives against funding constraints and presented our recommendation to judges.

## Education

B.S. in Statistics, American University · Expected May 2027 · GPA 3.91

**Selected coursework** · Introduction to Data Mining, Advanced Machine Learning, Neural Networks and Deep Learning, Database and AI, Numerical Linear Algebra, Introduction to Mathematical Statistics and Introduction to Stochastic Processes.

**Undergraduate Research Assistant · May 2026–Present**

- I formulated a constrained optimization problem to study how to reduce popularity bias in movie recommendations while preserving ranking quality.
- I selected hyperparameters on validation data, then compared the top-10 rankings with the baseline on a separate test set.

## Skills

- **Technical skills** · Python, R, SQL, machine learning, deep learning, neural networks, database design
- **Tools** · VS Code, Excel, Jupyter, Git, GitHub, SQLite, DB Browser for SQLite, pandas, NumPy, scikit-learn, PyTorch, Dash, Plotly, Matplotlib, Codex
- **Methods** · Data cleaning, data preprocessing, feature engineering, data mining, visualization, exploratory data analysis (EDA), statistical analysis, Pareto analysis (80/20), supervised learning, unsupervised learning, semi-supervised learning, clustering, dimensionality reduction, cross-validation, model evaluation metrics, constrained optimization, prompt engineering, chain-of-thought prompting, output verification, Generative AI (GANs and VAEs)
- **Interests** · Production systems, inventory management, constrained optimization, anomaly detection

## Using the app

Choose **Overview**, **Experience**, **Projects** or **Skills**. Filter by tool, search project descriptions or choose **Technical skills**, **Tools**, **Methods** or **Interests**. Try searching for `synthetic` to find the Costos demo. Chart counts show how often tools or topics appear in this CV. They do not measure proficiency.

The app reads the profile entries in [cv_data.py](cv_data.py). [app.py](app.py) handles filtering and builds the Dash interface and Plotly charts. I used AI coding assistance to develop the app. It contains portfolio descriptions and links, with no private company datasets.

## Run locally

```bash
git clone https://github.com/edu-sal/interactive-cv-dashboard.git
cd interactive-cv-dashboard
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open [the local CV](http://127.0.0.1:8050). If the Costos demo is already running on that port, start the CV on [port 8051](http://127.0.0.1:8051) instead.

```bash
python -c "from app import app; app.run(debug=True, port=8051)"
```

To check the profile data, filters and dashboard rendering, run these commands in the same environment.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest tests/test_cv_data_contract.py tests/test_dashboard.py
```
