from datetime import datetime

from app import app, filter_projects, flatten_skills, make_project_cards, make_timeline_figure, refresh_dashboard, split_experience_sections
from cv_data import EXPERIENCE


def test_internship_and_student_projects_are_separate():
    work, projects = split_experience_sections(EXPERIENCE)
    assert len(work) == 1
    assert len(projects) == 2
    assert "Curfimex" in work[0]["company"]
    assert "George Hacks" in projects[0]["company"]
    assert "Goldman Sachs" in projects[1]["company"]
    assert all('Intern' in item['role'] for item in work)


def test_month_timeline_does_not_expand_internship_to_a_full_year():
    figure = make_timeline_figure([EXPERIENCE[0]])
    trace = figure.data[0]
    assert trace.base[0] == datetime(2026, 5, 1)
    assert trace.x[0] == (datetime(2026, 9, 1) - datetime(2026, 5, 1)).total_seconds() * 1000
    assert 'May 2026 - Aug 2026' == trace.customdata[0][0]


def test_search_and_skill_context_filters():
    assert [row['name'] for row in filter_projects(['Dash'], 'synthetic')] == ['Costos Dashboard Demo']
    tools = [row["skill"] for row in flatten_skills("Tools")]
    first = tools.index("SQLite")
    assert tools[first:first + 6] == ["SQLite", "DB Browser for SQLite", "pandas", "NumPy", "scikit-learn", "PyTorch"]
    assert [row["name"] for row in filter_projects(["SQLite"], "capacity")] == [
        "AI Project in Production Planning"
    ]
    assert [row["name"] for row in filter_projects([], "semantic similarity")] == [
        "AI Project in Production Planning"
    ]
    assert {"category": "Tools", "skill": "GitHub"} in flatten_skills("Tools")
    assert [row["name"] for row in filter_projects(["Product concept"], "meal")] == ["FoodBridge"]
    assert [row["name"] for row in filter_projects([], "endowment")] == ["Goldman Sachs Case Competition"]
    assert {"category": "Interests", "skill": "Production systems"} in flatten_skills("Interests")
    technical = {row["skill"] for row in flatten_skills("Technical skills")}
    assert technical == {"Python", "R", "SQL", "machine learning", "deep learning", "neural networks", "database design"}
    topics = {row["skill"] for row in flatten_skills("Methods")}
    assert {"semi-supervised learning", "cross-validation", "clustering", "Generative AI (GANs and VAEs)", "model evaluation metrics"} <= topics
    assert {"prompt engineering", "chain-of-thought prompting", "output verification"} <= topics
    assert {"category": "Interests", "skill": "anomaly detection"} in flatten_skills("Interests")
    assert {"category": "Interests", "skill": "constrained optimization"} in flatten_skills("Interests")
    assert "constrained optimization" in topics
    assert not flatten_skills('Missing category')


def test_callback_and_dash_endpoints_render_without_scores():
    for view in ['overview', 'experience', 'projects', 'skills']:
        output = refresh_dashboard('All', [], '', view)
        assert len(output) == 15
        assert sum(style['display'] == 'block' for style in output[-4:]) == 1
    client = app.server.test_client()
    assert client.get('/').status_code == 200
    layout = client.get('/_dash-layout')
    assert layout.status_code == 200
    assert 'Project Experience' in layout.get_data(as_text=True)
    assert 'Costos, SQLite, FoodBridge' in layout.get_data(as_text=True)
    assert 'education-grid' in layout.get_data(as_text=True)
    education = str(refresh_dashboard('All', [], '', 'overview')[9])
    assert 'popularity bias' in education and 'Selected coursework' in education
    assert "Numerical Linear Algebra" in education and "Introduction to Stochastic Processes" in education
    assert "Undergraduate Research Assistant" in education and "separate test set" in education
    assert "I use Python to analyze data and build dashboards." in layout.get_data(as_text=True)
    assert "bias in decision systems" in layout.get_data(as_text=True)
    assert "production planners, inventory managers, data analysts, and operations research analysts" in layout.get_data(as_text=True)
    assert "My coursework includes machine learning, cross-validation, deep learning and neural networks" in layout.get_data(as_text=True)
    assert 'skill-min' not in layout.get_data(as_text=True)
    assert 'awards-grid' not in layout.get_data(as_text=True)
    assert 'Scholarships' not in layout.get_data(as_text=True)



def test_projects_without_links_render_without_fabricated_anchors():
    from cv_data import PROJECTS
    for project in (PROJECTS[1], PROJECTS[3]):
        card = make_project_cards([project])[0]
        assert all(getattr(child, "href", None) is None for child in card.children)
    proposal = str(make_project_cards([PROJECTS[1]]))
    assert "three packaging schedules" in proposal and "Jan 2027" in proposal
    assert [item["name"] for item in filter_projects([], "Jan 2027")] == ["AI Project in Production Planning"]


def test_empty_filters_and_award_removal_keep_callback_outputs_valid():
    import json
    from plotly.utils import PlotlyJSONEncoder
    output = refresh_dashboard("Tools", ["missing-tool"], "no-match", "projects")
    assert len(output) == 15
    rendered = json.dumps(output, cls=PlotlyJSONEncoder).lower()
    assert "scholarship" not in rendered
    assert "sandler" not in rendered
    assert "colab" not in rendered
    assert "awards" not in rendered
    callback = next(iter(app.callback_map.values()))
    assert len(callback["output"]) == len(output)
