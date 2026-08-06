import pandas as pd


def export_excel(report, path):

    with pd.ExcelWriter(
        path,
        engine="xlsxwriter"
    ) as writer:

        for name, df in report.items():

            df.to_excel(
                writer,
                sheet_name=name,
                index=False
            )