OK_FORMAT = True

test = {'name': 'linear_regression_method_chaining', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> x_test = np.array([1, 2, 3, 4, 5])\n>>> y_test = np.array([3, 5, 7, 9, 11])\n>>> model = LinearRegression2()\n>>> model.fit(x_test, y_test) is model\nTrue\n>>> LinearRegression2().fit(x_test, y_test).get_coeffs() is not None\nTrue\n', 'hidden': False}], 'scored': True, 'type': 'doctest'}]}
