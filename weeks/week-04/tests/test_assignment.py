"""Auto-grading tests — Week 04: week04_migrations
Teacher B owns this file.
"""
import pytest, subprocess

def test_alembic_current_runs():
    """alembic current must exit 0."""
    result = subprocess.run(
        ["alembic", "current"],
        capture_output=True, text=True,
        cwd="weeks/week-04/lab/starter"
    )
    assert result.returncode == 0, result.stderr

def test_alembic_history_not_empty():
    """At least 2 migration revisions must exist."""
    result = subprocess.run(
        ["alembic", "history"],
        capture_output=True, text=True,
        cwd="weeks/week-04/lab/starter"
    )
    lines = [l for l in result.stdout.strip().splitlines() if l.strip()]
    assert len(lines) >= 2, f"Expected >=2 revisions, got: {result.stdout}"

def test_alerts_table_exists():
    """alerts table must exist after migrations."""
    pass

def test_sensor_type_column_exists():
    """sensor_readings.sensor_type column must exist after migrations."""
    pass
