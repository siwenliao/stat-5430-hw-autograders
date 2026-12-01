OK_FORMAT = True

test = {
    "name": "hw6_q3a",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # Outer join: one row for each of the 7 dogs from either table
                    "code": r"""
                    >>> set(merged1["dog"]) == {"Charlie", "Gus", "Stubby", "Toni", "Pearl", "Arya", "Shelby"}
                    True
                    >>> len(merged1) == 7
                    True
                    >>> {"dog", "nickname", "breed"} <= set(merged1.columns)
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
