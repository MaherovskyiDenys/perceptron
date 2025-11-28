import numpy as np
from perceptron.model import Perceptron

model = Perceptron()

# Test data
test = np.array([0.4, 0.6])

result = model.forward(test)
print(f"Result: {result.item():.3f}")
