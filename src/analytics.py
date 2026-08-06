# analytics.py

import re
import pandas as pd


TASKS = {
    1: {
        "name": "Зд01",
        "values": [0, 1]
    },
    2: {
        "name": "Зд02",
        "values": [0, 1]
    },
    3: {
        "name": "Зд03",
        "values": [0, 1]
    },
    4: {
        "name": "Зд04",
        "values": [0, 1]
    },
    5: {
        "name": "Зд05",
        "values": [0, 1]
    },
    "6 Критерий 1": {
        "name": "Зд06",
        "values": ["X", 0, 1, 2]
    },
    "7 Критерий 1": {
        "name": "Зд07",
        "values": ["X", 0, 1, 2]
    },
    "8 Критерий 1": {
        "name": "Зд08",
        "values": ["X", 0, 1, 2]
    },
}


def build_report(data: dict):

    info = build_info(
        data["results"]
    )


    tasks = build_tasks(
        data["variants"]
    )


    marks = build_marks(
        data["results"]
    )


    result = (
        info
        .merge(
            tasks,
            on="Муниципалитет",
            how="left"
        )
        .merge(
            marks,
            on="Муниципалитет",
            how="left"
        )
    )


    return {
        "Результаты": result
    }



# =====================================
# Общая информация
# =====================================

def build_info(df):

    result = (
        df
        .groupby("МСУ")
        .agg(
            {
                "ID ОО": "nunique",
                "Класс": "nunique",
                "МСУ": "count"
            }
        )
        .rename(
            columns={
                "ID ОО": "Количество школ",
                "Класс": "Количество классов",
                "МСУ": "Количество работ"
            }
        )
        .reset_index()
    )


    result.insert(
        0,
        "НомерПп",
        range(
            1,
            len(result) + 1
        )
    )


    return (
        result
        .rename(
            columns={
                "МСУ": "Муниципалитет"
            }
        )
    )



# =====================================
# А) Распределение баллов по заданиям
# =====================================

def build_tasks(df):

    rows = []


    for mсу, group in df.groupby("МСУ"):

        row = {
            "Муниципалитет": mсу
        }


        total = len(group)


        for column, config in TASKS.items():


            values = (
                group[column]
                .astype(str)
                .str.strip()
                .replace(
                    {
                        "х": "X",
                        "Х": "X"
                    }
                )
                .value_counts()
            )


            for value in config["values"]:

                count = values.get(
                    value,
                    0
                )


                row[
                    f"{config['name']}_{value}"
                ] = count


                row[
                    f"{config['name']}_{value}%"
                ] = round(
                    count / total * 100,
                    2
                )


        rows.append(row)


    return pd.DataFrame(rows)



# =====================================
# Б) Распределение по отметкам
# =====================================

def extract_mark(value):

    if pd.isna(value):
        return None


    match = re.search(
        r"(\d)",
        str(value)
    )


    if match:
        return int(
            match.group(1)
        )


    return None



def build_marks(df):

    df = df.copy()


    df["Отметка"] = (
        df["Уровень подготовки"]
        .apply(extract_mark)
    )


    total = (
        df
        .groupby("МСУ")
        .size()
    )


    marks = (
        df
        .groupby(
            [
                "МСУ",
                "Отметка"
            ]
        )
        .size()
        .unstack(
            fill_value=0
        )
    )


    for mark in [2, 3, 4, 5]:

        if mark not in marks.columns:
            marks[mark] = 0


        marks[
            f"{mark} %"
        ] = (
            marks[mark]
            /
            total
            *
            100
        ).round(2)



    return (
        marks[
            [
                2,
                3,
                4,
                5,
                "2 %",
                "3 %",
                "4 %",
                "5 %",
            ]
        ]
        .reset_index()
        .rename(
            columns={
                "МСУ": "Муниципалитет"
            }
        )
    )