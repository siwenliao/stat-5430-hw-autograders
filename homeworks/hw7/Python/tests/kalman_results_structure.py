OK_FORMAT = True

test = {'name': 'kalman_results_structure', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import pandas as pd\n>>> isinstance(results, pd.DataFrame)\nTrue\n>>> results.shape == (5, 3)\nTrue\n>>> list(results.columns) == ["yt", "lower", "upper"]\nTrue\n', 'hidden': False}], 'scored': True, 'type': 'doctest'}]}
