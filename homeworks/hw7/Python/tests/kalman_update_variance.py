OK_FORMAT = True

test = {'name': 'kalman_update_variance', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> kf = TVIKalman(0.5, 0.5)\n>>> kf.update(2.0)\n>>> bool(np.isclose(kf.filter_variance, 0.375))\nTrue\n', 'hidden': True}], 'scored': True, 'type': 'doctest'}]}
