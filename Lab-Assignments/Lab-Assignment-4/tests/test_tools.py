import os
from pathlib import Path
import pytest
from tools.project_tools import read_project_file, search_project, BASE_DIR

def test_read_project_file_success():
    # Read README.md which we know exists
    content = read_project_file.func("README.md")
    assert "Mock Web Application Project" in content
    assert "Intentional Flaws" in content

def test_read_project_file_not_found():
    content = read_project_file.func("nonexistent_file.py")
    assert "Error: File" in content
    assert "does not exist" in content

def test_read_project_file_traversal_denied():
    # Try path traversal to parent directory
    content = read_project_file.func("../knowledge/coding_standards.txt")
    assert "Access denied" in content
    assert "lies outside the sample_project directory" in content

def test_search_project_success():
    # Search for a query that we know is in database.py
    results = search_project.func("SQL injection risk")
    assert "database.py" in results
    assert "Line" in results

def test_search_project_no_match():
    results = search_project.func("nonexistent_string_xyz_123")
    assert "No matches found" in results

def test_search_project_empty():
    results = search_project.func("")
    assert "Error" in results
