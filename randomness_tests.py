import math


def frequency_test(bits):
    """
    Monobit/Frequency Test.
    Checks whether the number of 0s and 1s is approximately equal.
    """

    n = len(bits)

    ones = bits.count("1")
    zeros = bits.count("0")

    s = abs(ones - zeros)

    test_statistic = s / math.sqrt(n)

    p_value = math.erfc(test_statistic / math.sqrt(2))

    passed = p_value >= 0.01

    return p_value, passed


def runs_test(bits):
    """
    Runs Test.
    Checks whether the sequence changes between 0 and 1
    in a reasonably random way.
    """

    n = len(bits)

    ones = bits.count("1")
    pi = ones / n

    # Runs test requires approximately equal 0/1 proportions
    if abs(pi - 0.5) >= 2 / math.sqrt(n):
        return 0.0, False

    runs = 1

    for i in range(1, n):
        if bits[i] != bits[i - 1]:
            runs += 1

    expected_runs = 2 * n * pi * (1 - pi)

    denominator = 2 * math.sqrt(2 * n) * pi * (1 - pi)

    if denominator == 0:
        return 0.0, False

    z = abs(runs - expected_runs) / denominator

    p_value = math.erfc(z / math.sqrt(2))

    passed = p_value >= 0.01

    return p_value, passed


def analyze_randomness(bits):

    total = len(bits)

    zeros = bits.count("0")
    ones = bits.count("1")

    zero_ratio = zeros / total
    one_ratio = ones / total

    # Shannon entropy
    entropy = 0

    for probability in [zero_ratio, one_ratio]:
        if probability > 0:
            entropy -= probability * math.log2(probability)

    # Statistical tests
    frequency_p, frequency_pass = frequency_test(bits)

    runs_p, runs_pass = runs_test(bits)

    print("\n========== QRNG RANDOMNESS ANALYSIS ==========")

    print("Total Bits :", total)
    print("Zeros      :", zeros)
    print("Ones       :", ones)

    print("0 Ratio    :", round(zero_ratio, 4))
    print("1 Ratio    :", round(one_ratio, 4))

    print("Entropy    :", round(entropy, 4))

    print("\n----- Statistical Tests -----")

    print(
        "Frequency Test :",
        "PASS" if frequency_pass else "FAIL",
        "| p-value:",
        round(frequency_p, 6)
    )

    print(
        "Runs Test      :",
        "PASS" if runs_pass else "FAIL",
        "| p-value:",
        round(runs_p, 6)
    )

    print("==============================================")


if __name__ == "__main__":

    from qrng_engine import generate_random_bits

    print("\nGenerating 1000 quantum random bits...")

    random_bits = generate_random_bits(1000)

    analyze_randomness(random_bits)