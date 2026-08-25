from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def generate_random_bits(number_of_bits):
    bits = ""

    for _ in range(number_of_bits):
        circuit = QuantumCircuit(1, 1)

        # Quantum superposition
        circuit.h(0)

        # Measure qubit
        circuit.measure(0, 0)

        simulator = AerSimulator()

        result = simulator.run(
            circuit,
            shots=1,
            memory=True
        ).result()

        bits += result.get_memory()[0]

    return bits


def bits_to_number(bits):
    return int(bits, 2)


# Generate 1000 quantum random bits
random_bits = generate_random_bits(1000)

# Take first 16 bits and convert them to a number
random_number = bits_to_number(random_bits[:16])


print("\n========== QRNG RESULT ==========")

print("\nQuantum Random Bits:")
print(random_bits)

print("\nTotal Bits:", len(random_bits))

print("\nGenerated Random Number:", random_number)

print("\n=================================")