from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def generate_random_bits(number_of_bits):
    bits = ""

    simulator = AerSimulator()

    for _ in range(number_of_bits):
        circuit = QuantumCircuit(1, 1)

        circuit.h(0)
        circuit.measure(0, 0)

        result = simulator.run(
            circuit,
            shots=1,
            memory=True
        ).result()

        bits += result.get_memory()[0]

    return bits