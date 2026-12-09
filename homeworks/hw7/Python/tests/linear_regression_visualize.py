OK_FORMAT = True

test = {'name': 'linear_regression_visualize', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> import matplotlib.pyplot as plt\n>>> x_test = np.array([1, 2, 3, 4, 5])\n>>> y_test = np.array([3, 5, 7, 9, 11])\n>>> model = LinearRegression2()\n>>> _ = model.fit(x_test, y_test)\n>>> callable(model.visualize)\nTrue\n>>> plt.switch_backend("Agg")\n>>> _ = model.visualize()\n>>> plt.close("all")\n', 'hidden': False}], 'scored': True, 'type': 'doctest'}]}
