OK_FORMAT = True

test = {
    "name": "hw6_q4b",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # 3 x 2 table, right column names, each species paired with its short name
                    "code": r"""
                    >>> name_key.shape == (3, 2)
                    True
                    >>> list(name_key.columns) == ["long name", "short name"]
                    True
                    >>> dict(zip(name_key["long name"], name_key["short name"])) == {
                    ...     "Iris-setosa": "s",
                    ...     "Iris-versicolor": "vers",
                    ...     "Iris-virginica": "virg",
                    ... }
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
