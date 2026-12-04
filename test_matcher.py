from matcher import extract_keywords, match_resume


def test_extract_keywords_removes_stopwords():
    words = extract_keywords("We are looking for a Python developer")
    assert "python" in words
    assert "the" not in words and "for" not in words


def test_perfect_match():
    result = match_resume("python sql docker", "python sql docker")
    assert result["score"] == 100
    assert result["missing"] == []


def test_partial_match():
    result = match_resume("python sql", "python sql docker aws")
    assert result["score"] == 50
    assert result["missing"] == ["aws", "docker"]


def test_empty_job_description():
    assert match_resume("python", "")["score"] == 0
