OK_FORMAT = True

test = {'name': 'linear_regression_coefficients', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> x_test = np.array([1, 2, 3, 4, 5])\n>>> y_test = np.array([3, 5, 7, 9, 11])\n>>> original = LinearRegression()\n>>> _ = original.fit(x_test, y_test)\n>>> updated = LinearRegression2()\n>>> _ = updated.fit(x_test, y_test)\n>>> bool(np.allclose(updated.get_coeffs(), original.get_coeffs()))\nTrue\n', 'hidden': True}], 'scored': True, 'type': 'doctest'}]}
