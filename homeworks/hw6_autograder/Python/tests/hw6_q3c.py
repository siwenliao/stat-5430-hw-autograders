OK_FORMAT = True

test = {
    "name": "hw6_q3c",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # Right join: exactly the 5 dogs in dataset2; Arya has no nickname
                    "code": r"""
                    >>> set(merged3["dog"]) == {"Charlie", "Gus", "Toni", "Arya", "Shelby"}
                    True
                    >>> len(merged3) == 5
                    True
                    >>> bool(merged3.loc[merged3["dog"] == "Arya", "nickname"].isna().all())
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
