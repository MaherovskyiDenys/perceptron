import numpy as np
from perceptron.utils import sigmoid

class Perceptron:
    def __init__(self):
        self.weights = np.random.rand(2)  # (2, )

        self.bias = np.zeros((1,))  # (1, )

    def forward(self, x: np.array) -> np.array:
        """
        Forward pass - return the output
        :x np.array with dimension (2,)
        :return the output np.array with dimension (1,)
        """
        delta = np.dot(x, self.weights) + self.bias
        return sigmoid(delta)
