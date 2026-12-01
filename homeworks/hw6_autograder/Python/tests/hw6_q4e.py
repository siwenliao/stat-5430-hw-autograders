OK_FORMAT = True

test = {
    "name": "hw6_q4e",
    "points": 3,
    "suites": [
        {
            "cases": [
                {
                    # 150 rows x 5 variables = 750 rows; columns in the required order
                    "code": r"""
                    >>> list(long_iris.columns) == ["row", "variable", "value"]
                    True
                    >>> len(long_iris) == 750
                    True
                    """,
                    "hidden": False,
                },
                {
                    # Already sorted: re-sorting by row then variable changes nothing
                    "code": r"""
                    >>> list(long_iris.index) == list(long_iris.sort_values(["row", "variable"]).index)
                    True
                    """,
                    "hidden": False,
                },
                {
                    # Spot check: row 0's five values equal the first row of iris
                    "code": r"""
                    >>> row0 = long_iris[long_iris["row"] == 0].set_index("variable")["value"]
                    >>> all(row0[col] == iris.loc[0, col] for col in ["a", "b", "c", "d", "e"])
                    True
                    """,
                    "hidden": False,
                },
            ],
            "scored": True,
            "type": "doctest",
        },
    ],
}
