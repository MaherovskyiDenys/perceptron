# Perceptron

A minimal perceptron neural network written in Python using only NumPy.  
This project is for educational purposes — to better understand the foundations of AI and how neural networks process inputs, weights, and activation functions.

## Description

It takes 2 inputs and produces 1 output with no hidden layers.

Key concepts were used in this code:
- Weight initialization
- Bias term
- Dot product
- Sigmoid as an activation function
- Forward pass

## Getting Started

### Dependencies

* Numpy ~ 2.3.5
* Python > 3.10

### Executing program

Import class `Perceptron` from `/perceptron/model`

Use `forward` method to forward pass


```

from perceptron.model import Perceptron
import numpy as np

model = Perceptron()

# Example input
x = np.array([0.6, 0.3])
output = model.forward(x)

print(output)

```

## Authors

Contributors names and contact info

[Denys Maherovskyi](https://github.com/MaherovskyiDenys)

## Version History
* 0.1
    * Initial Release

## License

This project is licensed under the MIT License - see the LICENSE.md file for details
