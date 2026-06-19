import numpy as np

def sigmoid(x: np.array):
    return 1 / (1 + np.exp(-x))

def softmax(x: np.array, axis = -1):
    x_max = np.max(x, axis = axis, keepdims = True)
    x_shifted = x - x_max
    x_exp = np.exp(x_shifted)
    exp_sum = np.sum(x_exp, axis = axis, keepdims = True)
    return x_exp / exp_sum

def init_network():
    network = {}
    network['W1'] = np.array([
        [0.1, 0.3, 0.5],
        [0.2, 0.4, 0.6]
    ])
    network['W2'] = np.array([
        [0.3, 0.6],
        [0.4, 0.8],
        [0.9, 1.0]
    ])
    network['b1'] = np.array([0.1, 0.2, 0.3])
    network['b2'] = np.array([0.1, 0.2])
    return network

def forward(network: dict, x: float):
    W1, W2 = network['W1'], network['W2']
    b1, b2 = network['b1'], network['b2']
    a1 = np.dot(x, W1) + b1
    y1 = sigmoid(a1)
    a2 = np.dot(y1, W2) + b2
    y2 = softmax(a2)
    return y2