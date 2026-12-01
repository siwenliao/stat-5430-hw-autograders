OK_FORMAT = True

test = {
    "name": "hw6_q4c",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    # iris itself is unchanged; the new DataFrame has the right short
                    # names and no repeated 'long name' column
                    "code": r"""
                    >>> list(iris.columns) == ["a", "b", "c", "d", "e"]
                    True
                    >>> len(iris_with_short_names) == 150
                    True
                    >>> "short name" in iris_with_short_names.columns
                    True
                    >>> "long name" in iris_with_short_names.columns
                    False
                    >>> species_to_short = {"Iris-setosa": "s", "Iris-versicolor": "vers", "Iris-virginica": "virg"}
                    >>> bool((iris_with_short_names["e"].map(species_to_short) == iris_with_short_names["short name"]).all())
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
