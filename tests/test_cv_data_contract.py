"""Check the public CV's scope, dates, links and coursework labels."""

from cv_data import EDUCATION, EXPERIENCE, PROFILE, PROJECTS, SKILLS
from scripts.validate_cv_data import validate


def test_cv_data_satisfies_the_renderer_contract():
    assert validate() == []


def test_public_project_cards_and_links():
    assert [item["name"] for item in PROJECTS] == [
        "Costos Dashboard Demo", "AI Project in Production Planning",
        "FoodBridge", "Goldman Sachs Case Competition",
    ]
    assert {item["name"]: item["link"] for item in PROJECTS if "link" in item} == {
        "Costos Dashboard Demo": "https://github.com/edu-sal/costos-dashboard",
        "FoodBridge": "https://github.com/damianleng/food-bridge",
    }
    assert all(not {"score", "impact", "rating"}.intersection(item) for item in PROJECTS)
    assert PROFILE["links"]["GitHub"] == "https://github.com/edu-sal"
    assert PROFILE["links"]["Résumé (PDF)"] == (
        "https://github.com/edu-sal/edu-sal/blob/main/Eduardo_Salgado_Liceaga_Resume.pdf"
    )


def test_skills_and_interests_are_distinct():
    assert list(SKILLS) == ["Technical skills", "Tools", "Methods", "Interests"]
    assert SKILLS["Technical skills"] == [
        "Python", "R", "SQL", "machine learning", "deep learning", "neural networks", "database design",
    ]
    assert SKILLS["Tools"] == [
        "VS Code", "Excel", "Jupyter", "Git", "GitHub", "SQLite", "DB Browser for SQLite", "pandas",
        "NumPy", "scikit-learn", "PyTorch", "Dash", "Plotly", "Matplotlib", "Codex",
    ]
    assert SKILLS["Methods"] == [
        "Data cleaning", "data preprocessing", "feature engineering", "data mining", "visualization",
        "exploratory data analysis (EDA)", "statistical analysis", "Pareto analysis (80/20)", "supervised learning",
        "unsupervised learning", "semi-supervised learning", "clustering", "dimensionality reduction",
        "cross-validation", "model evaluation metrics", "constrained optimization", "prompt engineering",
        "chain-of-thought prompting", "output verification", "Generative AI (GANs and VAEs)",
    ]
    assert SKILLS["Interests"] == [
        "Production systems", "inventory management", "constrained optimization", "anomaly detection",
    ]


def test_introduction_describes_education_experience_and_people_to_connect_with():
    summary = PROFILE["summary"]
    assert summary.startswith("Hi, I’m Eduardo Salgado-Liceaga.")
    assert "specializing in applied statistics and minoring in mathematics" in summary
    assert "Python, Machine Learning & AI" in PROFILE["headline"]
    assert "I use Python to analyze data and build dashboards." in summary
    assert "I’ve worked with machine learning and deep learning models." in summary
    assert "When I use AI to help write code, I check the results against the data I’m given." in summary
    assert "In my undergraduate research, I study how bias in decision systems affects evaluation metrics" in summary
    assert "whether constrained optimization can reduce that bias while maintaining similar performance" in summary
    assert "movie" not in summary.lower()
    assert "how they spot unusual patterns" in summary
    assert "I’d like to connect with production planners, inventory managers, data analysts, and operations research analysts." in summary
    assert summary.endswith("decide what to produce when capacity is limited.")
    assert "Curfimex" not in summary and "Costos" not in summary


def test_anomaly_detection_is_an_interest_only():
    assert [name for name, entries in SKILLS.items() if "anomaly detection" in entries] == ["Interests"]
    for group in (EXPERIENCE, PROJECTS, EDUCATION):
        assert "anomaly detection" not in str(group).lower()


def test_cross_validation_is_not_attributed_to_the_project():
    for group in (EXPERIENCE, PROJECTS, EDUCATION, PROFILE):
        assert "cross-validation" not in str(group).lower()


def test_experience_matches_dates_and_section_order():
    assert [(item["role"], item["date_range"]) for item in EXPERIENCE] == [
        ("Data Science Intern", "May 2026 - Aug 2026"),
        ("Business & Presentation Contributor", "Apr 2026"),
        ("Team Lead (Student Case Competition)", "Apr 2026"),
    ]
    assert [item["section"] for item in EXPERIENCE] == ["work", "project", "project"]
    assert EXPERIENCE[0]["company"].startswith("Curfimex")
    assert EXPERIENCE[0]["end_month"] == "2026-08"


def test_internship_includes_python_analysis_of_supplied_files():
    costs = " ".join(EXPERIENCE[0]["highlights"])
    assert len(EXPERIENCE[0]["highlights"]) == 5
    assert "Designed Costos, a Python and Dash dashboard" in costs
    assert "monthly manufacturing costs" in costs
    assert "cost per kilogram across production batches" in costs
    assert "Verified dashboard calculations" in costs and "refined prompts for Codex" in costs
    assert "Pareto (80/20) charts in Plotly" in costs and "presented findings" in costs
    assert "Use Python to analyze monthly costs from Excel files the team provides" in costs
    assert "flag incomplete reporting periods" in costs
    assert "fictional batch" in PROJECTS[0]["description"]
    assert "no connection to company systems" in PROJECTS[0]["details"]
    assert "synthetic data" in PROJECTS[0]["details"]
    assert "Dash" in PROJECTS[0]["tech"]


def test_proposal_describes_schedules_and_distinguishes_sql_from_search():
    proposal = PROJECTS[1]
    assert proposal["date"] == "Jan 2027"
    assert proposal["description"].startswith("I proposed an undergraduate project")
    assert "producing early" in proposal["description"]
    for phrase in ("three packaging schedules", "three products", "one packaging line", "50 weeks"):
        assert phrase in proposal["details"]
    for phrase in (
        "Department of Information Technology and Analytics", "American University’s Kogod School of Business",
    ):
        assert phrase in proposal["description"]
    for phrase in (
        "SQLite", "inventory costs and delivery delays", "SQL queries would flag orders",
        "outside their scheduled windows", "capacity limits", "Semantic similarity search",
        "vector database", "could surface notes on similar delays",
    ):
        assert phrase in proposal["details"]


def test_team_contributions_and_award():
    assert "five-person" in PROJECTS[3]["description"]
    assert "teammates developed the software" in PROJECTS[2]["description"]
    for text in (PROJECTS[2]["details"], " ".join(EXPERIENCE[1]["highlights"])):
        assert "Our team earned the United Nations & FAO Problem Statement Winner award" in text


def test_degree_and_selected_coursework():
    assert len(EDUCATION) == 1
    education = EDUCATION[0]
    assert education["gpa"] == "3.91" and education["graduation"] == "Expected May 2027"
    assert "B.S. in Statistics" in education["degree"] and "Mathematics minor" in education["degree"]
    assert education["coursework"] == (
        "Introduction to Data Mining, Advanced Machine Learning, Neural Networks and Deep Learning, "
        "Database and AI, Numerical Linear Algebra, Introduction to Mathematical Statistics "
        "and Introduction to Stochastic Processes."
    )
    assert "dated_courses" not in education


def test_academic_work_stays_in_education():
    heading = EDUCATION[0]["research_heading"]
    assert heading == "Undergraduate Research Assistant · May 2026–Present"
    points = EDUCATION[0]["research"]
    assert len(points) == 2
    assert "constrained optimization" in points[0] and "popularity bias" in points[0]
    assert "selected hyperparameters on validation data" in points[1]
    assert "compared the top-10 rankings with the baseline on a separate test set" in points[1]
    assert all("popularity bias" not in str(section) for section in (PROFILE, EXPERIENCE, PROJECTS, SKILLS))
    assert all("http" not in point and "%" not in point for point in points)
