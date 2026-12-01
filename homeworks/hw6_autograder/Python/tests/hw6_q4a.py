OK_FORMAT = True

test = {
    "name": "hw6_q4a",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # 150 flowers, 5 columns named a-e, no header row read in as data
                    "code": r"""
                    >>> list(iris.columns) == ["a", "b", "c", "d", "e"]
                    True
                    >>> iris.shape == (150, 5)
                    True
                    >>> set(iris["e"]) == {"Iris-setosa", "Iris-versicolor", "Iris-virginica"}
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
