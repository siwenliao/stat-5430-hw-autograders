OK_FORMAT = True

test = {'name': 'kalman_confidence_interval', 'points': 1, 'suites': [{'cases': [{'code': '\n>>> import numpy as np\n>>> kf = TVIKalman(0.5, 0.5)\n>>> kf.update(2.0)\n>>> ci = kf.get_confidence_interval()\n>>> isinstance(ci, np.ndarray)\nTrue\n>>> ci.shape == (2,)\nTrue\n>>> bool(np.allclose(ci, [1.5 - 2*np.sqrt(0.375), 1.5 + 2*np.sqrt(0.375)]))\nTrue\n', 'hidden': False}], 'scored': True, 'type': 'doctest'}]}
