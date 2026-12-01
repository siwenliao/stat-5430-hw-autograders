OK_FORMAT = True

test = {
    "name": "hw6_q3d",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # Complete rows only: Charlie, Gus, Toni, with no missing values anywhere
                    "code": r"""
                    >>> set(merged4["dog"]) == {"Charlie", "Gus", "Toni"}
                    True
                    >>> bool(merged4.isna().any().any())
                    False
                    """,
                    "hidden": False,
                },
            ],
            "scored": True,
            "type": "doctest",
        },
    ],
}
