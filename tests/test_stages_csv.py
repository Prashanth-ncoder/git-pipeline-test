import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "stages.csv"


def load_stage_rows():
    with DATA_FILE.open(newline="") as handle:
        return list(csv.DictReader(handle))


def test_stages_csv_has_five_stages():
    rows = load_stage_rows()
    assert len(rows) == 5
    assert [row["stage"] for row in rows] == ["plan", "build", "test", "review", "release"]
