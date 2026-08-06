from pathlib import Path

from loader import load_results
from analytics import build_report
from exporter import export_excel


BASE = Path(__file__).parent.parent


if __name__ == "__main__":

    data = load_results(
        BASE / "data"
    )

    report = build_report(
        data
    )

    export_excel(
        report,
        BASE /
        "output" /
        "РДР_8кл_Математика_результаты.xlsx"
    )