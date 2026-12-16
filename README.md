# Eduardo Salgado-Liceaga | Interactive CV

[GitHub](https://github.com/edu-sal) · [LinkedIn](https://linkedin.com/in/edu-sal) · [Résumé (PDF)](https://github.com/edu-sal/edu-sal/blob/main/Eduardo_Salgado_Liceaga_Resume.pdf)

Hi, I’m Eduardo Salgado-Liceaga. I’m a senior studying statistics at American University, specializing in applied statistics and minoring in mathematics.

I use Python, R, SQL and Excel for data analysis and visualization. I’ve designed dashboards and presented findings to project teams.

In my undergraduate research, I study how bias in decision systems affects evaluation metrics and whether constrained optimization can reduce that bias while maintaining similar performance.

I’d like to connect with production planners, inventory managers, data analysts, and operations research analysts. I’m especially interested in how they spot unusual patterns in their data and decide what to produce when capacity is limited.

## Costos at Curfimex

From May through August 2026, I worked as a Data Science Intern at Curfimex, a leather manufacturer. I designed Costos, a Python and Dash workflow for comparing costs at Curfimex’s tanning and retanning plants. I defined the reporting requirements, refined prompts for Codex, my primary coding assistant, and tested the calculations against the original Excel records.

I compared monthly spending and cost per kilogram by customer and batch. I used Pareto analysis (80/20) to rank all recorded tanning costs, including water, electricity and chemicals. I discussed changes in chemical costs with colleagues.

I still use the dashboard to prepare and deliver monthly Excel reports on utility costs for both plants. I flag partial months so colleagues can compare water, electricity and ice costs over matching periods.

The [Costos demo](https://github.com/edu-sal/costos-dashboard) is an independent example with synthetic data and screenshots. It has no connection to company systems. You can filter fictional batches, review costs by customer and export Excel summaries. Each batch's weight counts once, even when the spreadsheet has several spending lines for that batch.

![Costos monthly overview with synthetic data](https://raw.githubusercontent.com/edu-sal/costos-dashboard/main/assets/screenshots/overview.png)

## Production Planning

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

**Undergraduate Research Assistant (Summer 2026) and Independent Research · May 2026–Present**

- I formulated a constrained optimization problem to study how to reduce popularity bias in movie recommendations while preserving ranking quality.
- I selected hyperparameters on validation data, then compared the top-10 rankings with the baseline on a separate test set.

## Skills

- **Technical skills** · Python, R, SQL, machine learning, deep learning, neural networks, database design
- **Tools** · VS Code, Excel, Jupyter, Git, GitHub, SQLite, pandas, NumPy, scikit-learn, PyTorch, Dash, Plotly, Matplotlib, Codex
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
