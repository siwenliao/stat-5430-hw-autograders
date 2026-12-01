OK_FORMAT = True

test = {
    "name": "hw6_q4d",
    "points": 2,
    "suites": [
        {
            "cases": [
                {
                    # First four columns renamed, in order
                    #
                    # The plot itself (2x2 histogram grid) isn't graded here —
                    # introspecting matplotlib figure/axes state through Otter's
                    # doctest runner is unreliable, and students often comment
                    # out plot calls, consistent with how plots are handled
                    # (i.e. not checked) in every other homework's autograder.
                    "code": r"""
                    >>> list(iris_with_short_names.columns[:4]) == ["s_len", "s_wid", "p_len", "p_wid"]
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
