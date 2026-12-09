OK_FORMAT = True

test = {'name': 'kalman_multiple_updates', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> kf = TVIKalman(0.5, 0.5)\n>>> kf.update(2.0)\n>>> kf.update(-1.0)\n>>> bool(np.isclose(kf.filter_mean, -1/11))\nTrue\n>>> bool(np.isclose(kf.filter_variance, 7/22))\nTrue\n', 'hidden': True}], 'scored': True, 'type': 'doctest'}]}
