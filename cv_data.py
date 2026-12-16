"""December 2026 portfolio entries for the interactive CV."""

PROFILE = {
    "name": "Eduardo Salgado-Liceaga",
    "headline": "Statistics Senior at American University | Python, SQL & Excel | Interested in Production Planning, Inventory Management and Anomaly Detection",
    "location": "Washington, D.C.",
    "email": "eddy9202003@gmail.com",
    "phone": "(202) 595-5801",
    "summary": (
        "Hi, I’m Eduardo Salgado-Liceaga. I’m a senior studying statistics at American University, "
        "specializing in applied statistics and minoring in mathematics. I use Python, R, SQL and "
        "Excel for data analysis and visualization. I’ve designed dashboards and presented "
        "findings to project teams. In my undergraduate research, I study how bias in decision "
        "systems affects evaluation metrics and whether constrained optimization can reduce that "
        "bias while maintaining similar performance. I’d like to connect with production planners, "
        "inventory managers, data analysts, and operations research analysts. I’m especially "
        "interested in how they spot unusual patterns in their data and decide what to produce "
        "when capacity is limited."
    ),
    "links": {
        "GitHub": "https://github.com/edu-sal",
        "LinkedIn": "https://linkedin.com/in/edu-sal",
        "Résumé (PDF)": "https://github.com/edu-sal/edu-sal/blob/main/Eduardo_Salgado_Liceaga_Resume.pdf",
        "Costos Dashboard Demo": "https://github.com/edu-sal/costos-dashboard",
        "FoodBridge team project": "https://github.com/damianleng/food-bridge",
    },
}

EXPERIENCE = [
    {
        "role": "Data Science Intern",
        "company": "Curfimex S.A. de C.V.",
        "location": "León, Guanajuato, Mexico",
        "start_year": 2026,
        "end_year": 2026,
        "start_month": "2026-05",
        "end_month": "2026-08",
        "date_range": "May 2026 - Aug 2026",
        "section": "work",
        "highlights": [
            "Designed Costos, a Python and Dash workflow for comparing leather manufacturing costs at "
            "Curfimex’s tanning and retanning plants. I compared monthly spending, cost per kilogram by "
            "customer and batch, variable costs and allocated fixed costs.",
            "Defined reporting requirements and refined prompts for Codex, my primary coding assistant. "
            "I tested dashboard changes and verified the calculations against the original Excel records.",
            "Used Pareto analysis (80/20) to rank all recorded tanning costs, including water, electricity "
            "and chemicals. I discussed changes in chemical costs with colleagues.",
            "After the internship, I continued preparing monthly utility reports for both plants. I use "
            "the Python dashboard to generate Excel reports and flag partial months so colleagues can "
            "compare water, electricity and ice costs over matching periods.",
        ],
        "tech": ["Python", "Excel", "Dash", "Plotly", "Codex", "Cost reporting", "Pareto analysis"],
    },
    {
        "role": "Business & Presentation Contributor",
        "company": "George Hacks x UN Reboot the Earth Hackathon",
        "location": "Washington, D.C.",
        "start_year": 2026,
        "end_year": 2026,
        "start_month": "2026-04",
        "end_month": "2026-04",
        "date_range": "Apr 2026",
        "section": "project",
        "highlights": [
            "Collaborated with two software engineering teammates to define FoodBridge's meal-planning features "
            "and prepare the pitch. My teammates implemented the software.",
            "Presented to judges and answered questions about multiple users and changing grocery prices. "
            "Our team earned the United Nations & FAO Problem Statement Winner award.",
        ],
        "tech": ["Product concept", "Team presentation", "Collaboration"],
    },
    {
        "role": "Team Lead (Student Case Competition)",
        "company": "Goldman Sachs Case Competition",
        "location": "Washington, D.C.",
        "start_year": 2026,
        "end_year": 2026,
        "start_month": "2026-04",
        "end_month": "2026-04",
        "date_range": "Apr 2026",
        "section": "project",
        "highlights": [
            "Led a five-person team evaluating endowment options for a fictional university. "
            "I organized meetings, compared options against the funding constraints and helped the group "
            "agree on a recommendation to present to judges, including Goldman Sachs employees.",
        ],
        "tech": ["Case analysis", "Team presentation", "Team leadership"],
    },
]

PROJECTS = [
    {
        "name": "Costos Dashboard Demo",
        "chart_label": "Costos",
        "badge": "Synthetic data demo",
        "description": (
            "How do monthly spending and cost per kilogram vary by customer and batch? "
            "Filter the dashboard, compare material costs and export the selected records to Excel."
        ),
        "details": (
            "I used Codex as my primary coding assistant for this standalone demo. It uses synthetic data "
            "and has no connection to company systems. It counts each batch's weight once and highlights "
            "the materials that together account for at least 80% of spending."
        ),
        "tech": ["Python", "Excel", "Dash", "Plotly", "Codex", "Cost reporting", "Pareto analysis"],
        "link": "https://github.com/edu-sal/costos-dashboard",
    },
    {
        "name": "Production Planning",
        "chart_label": "Production planning",
        "date": "Jan 2027",
        "description": (
            "I proposed an undergraduate project in the Department of "
            "Information Technology and Analytics at American University’s Kogod School of Business. "
            "When is it worth producing early and carrying extra inventory to avoid delays?"
        ),
        "details": (
            "I would use SQLite to compare inventory costs and delivery delays across three packaging schedules "
            "for three products sharing one packaging line over 50 weeks. SQL queries would flag orders outside "
            "their scheduled windows and weeks when production would exceed capacity limits. Semantic "
            "similarity search in a vector database could surface notes on similar delays."
        ),
        "tech": ["SQLite", "Production planning", "Inventory management"],
    },
    {
        "name": "FoodBridge",
        "description": (
            "At George Hacks, I helped shape the product concept and pitch for an AI-assisted "
            "meal planner and grocery list. My teammates developed the software."
        ),
        "details": (
            "I presented with the team and answered questions about multiple users and changing grocery "
            "prices. Our team earned the United Nations & FAO Problem Statement Winner award."
        ),
        "tech": ["Product concept", "Team presentation", "Collaboration"],
        "link": "https://github.com/damianleng/food-bridge",
    },
    {
        "name": "Goldman Sachs Case Competition",
        "chart_label": "Goldman Sachs case",
        "description": (
            "How should a fictional university fund its priorities within the limits of its endowment? "
            "I led a five-person student team through the decision."
        ),
        "details": (
            "I summarized the constraints, organized discussions and helped the team weigh alternatives. "
            "We presented our joint recommendation and reasoning to the judges."
        ),
        "tech": ["Case analysis", "Team presentation", "Team leadership"],
    },
]

SKILLS = {
    "Technical skills": [
        "Python", "R", "SQL", "machine learning", "deep learning", "neural networks", "database design",
    ],
    "Tools": [
        "VS Code", "Excel", "Jupyter", "Git", "GitHub", "SQLite", "pandas",
        "NumPy", "scikit-learn", "PyTorch", "Dash", "Plotly", "Matplotlib", "Codex",
    ],
    "Methods": [
        "Data cleaning", "data preprocessing", "feature engineering", "data mining", "visualization",
        "exploratory data analysis (EDA)", "statistical analysis", "Pareto analysis (80/20)", "supervised learning",
        "unsupervised learning", "semi-supervised learning", "clustering", "dimensionality reduction",
        "cross-validation", "model evaluation metrics", "constrained optimization", "prompt engineering",
        "chain-of-thought prompting", "output verification", "Generative AI (GANs and VAEs)",
    ],
    "Interests": [
        "Production systems", "inventory management", "constrained optimization", "anomaly detection",
    ],
}

EDUCATION = [
    {
        "degree": "B.S. in Statistics, Applied Statistics specialization, Mathematics minor",
        "school": "American University, College of Arts and Sciences",
        "year": 2027,
        "graduation": "Expected May 2027",
        "gpa": "3.91",
        "research_heading": "Undergraduate Research Assistant (Summer 2026) and Independent Research · May 2026–Present",
        "research": [
            "I formulated a constrained optimization problem to study how to reduce popularity bias in movie "
            "recommendations while preserving ranking quality.",
            "I selected hyperparameters on validation data, then compared the top-10 rankings with the baseline "
            "on a separate test set.",
        ],
        "coursework": (
            "Introduction to Data Mining, Advanced Machine Learning, Neural Networks and Deep Learning, "
            "Database and AI, Numerical Linear Algebra, Introduction to Mathematical Statistics "
            "and Introduction to Stochastic Processes."
        ),
    },
]
