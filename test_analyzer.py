from analyzer import parse_reply
import pytest

def test_parse_reply_valid():
    result = parse_reply('''{
        "title": "Associate Machine Learning Engineer",
        "skills": ["Python", "Machine Learning", "Data Analysis"]
    }''')
    assert result.title == "Associate Machine Learning Engineer"
def test_parse_reply_invalid_json():
    with pytest.raises(ValueError):
        parse_reply('''{
            "title": "Associate Machine Learning Engineer",
            "skills": ["Python", "Machine Learning", "Data Analysis"]
        ''')  # Missing closing brace
def test_parse_reply_invalid_work_mode():
    with pytest.raises(ValueError, match="work_mode"):
        parse_reply('''{
            "title": "Associate Machine Learning Engineer",
            "skills": ["Python", "Machine Learning", "Data Analysis"],
            "work_mode": "onsite"
        }''')