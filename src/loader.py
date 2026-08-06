from pathlib import Path
import pandas as pd


def load_results(folder: Path):

    variants = []
    results = []


    for file in folder.glob("*.xlsx"):

        book = pd.ExcelFile(file)


        for sheet in ["Вар. 1", "Вар. 2"]:

            if sheet in book.sheet_names:

                df = pd.read_excel(
                    file,
                    sheet_name=sheet
                )

                df["Вариант"] = sheet

                variants.append(df)



        if "Результаты" in book.sheet_names:

            df = pd.read_excel(
                file,
                sheet_name="Результаты"
            )

            results.append(df)



    return {
        "variants": pd.concat(
            variants,
            ignore_index=True
        ),

        "results": pd.concat(
            results,
            ignore_index=True
        )
    }