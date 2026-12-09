OK_FORMAT = True

test = {'name': 'kalman_update_mean', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> kf = TVIKalman(0.5, 0.5)\n>>> kf.update(2.0) is None\nTrue\n>>> bool(np.isclose(kf.filter_mean, 1.5))\nTrue\n', 'hidden': False}], 'scored': True, 'type': 'doctest'}]}
