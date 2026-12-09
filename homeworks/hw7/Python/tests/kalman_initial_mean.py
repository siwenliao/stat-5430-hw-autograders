OK_FORMAT = True

test = {'name': 'kalman_initial_mean', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> kf = TVIKalman(0.3, 0.7)\n>>> bool(np.isclose(kf.filter_mean, 0))\nTrue\n', 'hidden': False}], 'scored': True, 'type': 'doctest'}]}
