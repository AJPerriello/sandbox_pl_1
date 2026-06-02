import pennylane as qml
import numpy as np

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev)
def circuit(theta):
    qml.RX(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

if __name__ == "__main__":
    theta = np.pi / 4
    print("Result:", circuit(theta))
# test edit