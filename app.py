import streamlit as st
import math
from qrng_engine import generate_random_bits


# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Quantum Random Number Generator",
    page_icon="⚛️",
    layout="wide"
)


# ---------- RANDOMNESS TESTS ----------

def frequency_test(bits):
    n = len(bits)

    ones = bits.count("1")
    s = abs(ones - (n / 2))

    test_statistic = s / math.sqrt(n / 4)

    p_value = math.erfc(test_statistic / math.sqrt(2))

    return p_value, p_value >= 0.01


def runs_test(bits):
    n = len(bits)

    ones = bits.count("1")
    pi = ones / n

    if abs(pi - 0.5) >= 2 / math.sqrt(n):
        return 0.0, False

    runs = 1

    for i in range(1, n):
        if bits[i] != bits[i - 1]:
            runs += 1

    expected_runs = 2 * n * pi * (1 - pi)

    denominator = (
        2 * math.sqrt(2 * n) * pi * (1 - pi)
    )

    if denominator == 0:
        return 0.0, False

    z = abs(runs - expected_runs) / denominator

    p_value = math.erfc(z / math.sqrt(2))

    return p_value, p_value >= 0.01


def analyze_randomness(bits):

    total = len(bits)

    zeros = bits.count("0")
    ones = bits.count("1")

    zero_ratio = zeros / total
    one_ratio = ones / total

    entropy = 0

    for probability in [zero_ratio, one_ratio]:
        if probability > 0:
            entropy -= probability * math.log2(probability)

    frequency_p, frequency_pass = frequency_test(bits)

    runs_p, runs_pass = runs_test(bits)

    return {
        "total": total,
        "zeros": zeros,
        "ones": ones,
        "zero_ratio": zero_ratio,
        "one_ratio": one_ratio,
        "entropy": entropy,
        "frequency_p": frequency_p,
        "frequency_pass": frequency_pass,
        "runs_p": runs_p,
        "runs_pass": runs_pass
    }


# ---------- HEADER ----------

st.title("⚛️ Quantum Random Number Generator")

st.subheader(
    "Software-Based Quantum Randomness Analysis System"
)

st.write(
    "Generate random bits using a simulated quantum circuit "
    "and statistically analyse the generated randomness."
)


# ---------- SIDEBAR ----------

st.sidebar.header("⚙️ QRNG Settings")

number_of_bits = st.sidebar.selectbox(
    "Number of Random Bits",
    [100, 500, 1000],
    index=2
)


# ---------- GENERATE ----------

if st.button(
    "🎲 Generate Quantum Randomness",
    type="primary"
):

    with st.spinner("Generating quantum random bits..."):

        random_bits = generate_random_bits(number_of_bits)

    # First 16 bits → random number
    random_number = int(random_bits[:16], 2)

    # Analysis
    analysis = analyze_randomness(random_bits)

    st.success(
        "Quantum random data generated successfully!"
    )


    # ---------- MAIN RESULTS ----------

    st.header("📊 QRNG Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Bits",
        analysis["total"]
    )

    col2.metric(
        "Zeros",
        analysis["zeros"]
    )

    col3.metric(
        "Ones",
        analysis["ones"]
    )

    col4.metric(
        "Entropy",
        f'{analysis["entropy"]:.4f}'
    )


    # ---------- RANDOM NUMBER ----------

    st.subheader("🎯 Generated Random Number")

    st.code(
        str(random_number),
        language="text"
    )


    # ---------- RANDOM BITS ----------

    st.subheader("🔢 Quantum Random Bits")

    st.code(
        random_bits,
        language="text"
    )


    # ---------- STATISTICAL TESTS ----------

    st.subheader("🧪 Statistical Randomness Tests")

    test_col1, test_col2 = st.columns(2)

    with test_col1:

        st.write("### Frequency / Monobit Test")

        st.write(
            f'P-value: {analysis["frequency_p"]:.6f}'
        )

        if analysis["frequency_pass"]:
            st.success("✅ PASS")
        else:
            st.error("❌ FAIL")


    with test_col2:

        st.write("### Runs Test")

        st.write(
            f'P-value: {analysis["runs_p"]:.6f}'
        )

        if analysis["runs_pass"]:
            st.success("✅ PASS")
        else:
            st.error("❌ FAIL")


    # ---------- GRAPH ----------

    st.subheader("📈 Bit Distribution")

    chart_data = {
        "0": analysis["zeros"],
        "1": analysis["ones"]
    }

    st.bar_chart(chart_data)


    # ---------- QUALITY ----------

    st.subheader("🏆 Randomness Quality")

    if (
        analysis["entropy"] >= 0.99
        and analysis["frequency_pass"]
        and analysis["runs_pass"]
    ):

        st.success(
            "Excellent randomness characteristics detected."
        )

    elif analysis["entropy"] >= 0.95:

        st.info(
            "Good randomness characteristics detected."
        )

    else:

        st.warning(
            "Further randomness analysis is recommended."
        )


    # ---------- DOWNLOAD ----------

    result_text = f"""
QRNG RESULT
============

Total Bits: {analysis["total"]}

Zeros: {analysis["zeros"]}

Ones: {analysis["ones"]}

Entropy: {analysis["entropy"]:.4f}

Frequency Test:
P-value = {analysis["frequency_p"]:.6f}
Result = {"PASS" if analysis["frequency_pass"] else "FAIL"}

Runs Test:
P-value = {analysis["runs_p"]:.6f}
Result = {"PASS" if analysis["runs_pass"] else "FAIL"}

Generated Random Number:
{random_number}

Random Bits:
{random_bits}
"""

    st.download_button(
        label="📥 Download QRNG Result",
        data=result_text,
        file_name="qrng_result.txt",
        mime="text/plain"
    )


# ---------- FOOTER ----------

st.divider()

st.caption(
    "Capstone Project | Quantum Random Number Generator | "
    "Software-Based Quantum Circuit Simulation"
)