OK_FORMAT = True

test = {
    "name": "hw6_q3b",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # Left join: exactly the 5 dogs in dataset1; Pearl has no breed
                    "code": r"""
                    >>> set(merged2["dog"]) == {"Charlie", "Gus", "Stubby", "Toni", "Pearl"}
                    True
                    >>> len(merged2) == 5
                    True
                    >>> bool(merged2.loc[merged2["dog"] == "Pearl", "breed"].isna().all())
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
