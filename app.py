import streamlit as st
import time
from Crypto.Cipher import Blowfish


# ─────────────────────────────────────────────
# Padding helpers (PKCS#5-style, 8-byte block)
# ─────────────────────────────────────────────
def pad(data):
    plen = 8 - len(data) % 8
    return data + bytes([plen]) * plen


def unpad(data):
    return data[: -data[-1]]


# ─────────────────────────────────────────────
# Toy Feistel helpers
# ─────────────────────────────────────────────
def F(x):
    """Simple confusion/diffusion function (NOT cryptographically secure)."""
    return ((x << 1) & 0xFF) ^ (x >> 3)


def run_rounds(plaintext, key, rounds=4):
    data = plaintext.encode("utf-8")
    if len(data) < 2:
        data = data + b"\x00"
    L, R = data[0], data[1]

    results = []
    for i in range(1, rounds + 1):
        L, R = R, L ^ F(R)          # Feistel swap
        results.append((i, L, R, F(R)))
    return results


def feistel_round_diagram(round_num, L, R, F_val):
    diagram = f"""
    digraph G {{
        rankdir=LR;
        node [shape=box, style=filled, color=lightblue];

        L_prev [label="L({round_num - 1}) = {L}"];
        R_prev [label="R({round_num - 1}) = {R}"];
        F_func [label="F(R) = {F_val}", shape=ellipse, color=lightgreen];

        L_next [label="L({round_num})"];
        R_next [label="R({round_num})"];

        L_prev -> F_func;
        R_prev -> F_func;
        F_func -> L_next [label="XOR"];
        R_prev -> R_next;
    }}
    """
    st.graphviz_chart(diagram)


# ─────────────────────────────────────────────
# Toy mode
# ─────────────────────────────────────────────
def toy_mode():
    st.subheader("🧩 Toy Blowfish Step-by-Step")
    st.info(
        "This is **not** the real Blowfish cipher. "
        "It is a simplified Feistel simulation for educational purposes only."
    )

    key = st.text_input("Enter Toy Key", "ToyKey")
    plaintext = st.text_input("Enter Toy Plaintext (first 2 chars used)", "AB")
    num_rounds = st.slider("Number of Rounds", 2, 8, 4)

    if not plaintext:
        st.warning("Please enter at least one character of plaintext.")
        return

    rounds_data = run_rounds(plaintext, key, rounds=num_rounds)

    mode = st.radio("Choose Round Navigation:", ["Manual Slider", "Auto-Play Animation"])

    if mode == "Manual Slider":
        round_idx = st.slider("Select Round", 1, num_rounds, 1) - 1
        rnd, L, R, fval = rounds_data[round_idx]
        st.markdown(f"**Round {rnd}** — L = `{L}` | R = `{R}` | F(R) = `{fval}`")
        feistel_round_diagram(rnd, L, R, fval)

    else:  # Auto-Play
        placeholder = st.empty()
        for rnd, L, R, fval in rounds_data:
            with placeholder.container():
                st.markdown(f"**Round {rnd}** — L = `{L}` | R = `{R}` | F(R) = `{fval}`")
                feistel_round_diagram(rnd, L, R, fval)
            time.sleep(1.2)

    # Final toy ciphertext
    final_L = rounds_data[-1][1]
    final_R = rounds_data[-1][2]
    toy_ct = bytes([final_L & 0xFF, final_R & 0xFF])
    st.success("Final Toy Cipher (hex): " + toy_ct.hex().upper())

    # Round table
    st.markdown("### Round Summary")
    table_data = {
        "Round": [r[0] for r in rounds_data],
        "L": [r[1] for r in rounds_data],
        "R": [r[2] for r in rounds_data],
        "F(R)": [r[3] for r in rounds_data],
    }
    st.table(table_data)


# ─────────────────────────────────────────────
# Real Blowfish mode
# ─────────────────────────────────────────────
def real_mode():
    st.subheader("🔐 Real Blowfish Encryption / Decryption")
    st.info("Uses **pycryptodome**'s Blowfish implementation in ECB mode with PKCS#5 padding.")

    key_str = st.text_input("Enter Key (4–56 bytes)", "SecretKey")
    plaintext_str = st.text_area("Enter Plaintext", "Blowfish test message")

    key = key_str.encode()
    plaintext = plaintext_str.encode()

    # Validate key length
    if not (4 <= len(key) <= 56):
        st.error(f"Key must be between 4 and 56 bytes. Current length: {len(key)} bytes.")
        return

    if st.button("Encrypt & Decrypt"):
        # Encrypt
        cipher = Blowfish.new(key, Blowfish.MODE_ECB)
        padded_text = pad(plaintext)
        ciphertext = cipher.encrypt(padded_text)

        # Decrypt
        decipher = Blowfish.new(key, Blowfish.MODE_ECB)
        decrypted = unpad(decipher.decrypt(ciphertext))

        # Results
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Plaintext**")
            st.code(plaintext.decode(errors="replace"), language="plaintext")

        with col2:
            st.markdown("**Decrypted**")
            st.code(decrypted.decode(errors="replace"), language="plaintext")

        st.markdown("**Ciphertext (hex)**")
        st.code(ciphertext.hex().upper(), language="plaintext")

        st.success(f"✅ Encryption successful! Ciphertext: {ciphertext.hex().upper()}")

        # Integrity check
        if decrypted == plaintext:
            st.success("✅ Decryption verified — plaintext matches original.")
        else:
            st.error("❌ Decryption mismatch!")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
def main():
    st.set_page_config(page_title="Blowfish Simulator", page_icon="🔐", layout="wide")
    st.title("🔐 Blowfish Algorithm Simulator")
    st.markdown(
        "An interactive tool to explore the **Blowfish cipher** — "
        "both as an educational Feistel simulation and as a real encryption demo."
    )

    mode = st.sidebar.radio("Choose Mode", ["🧩 Toy Simulation", "🔐 Real Implementation"])

    if mode == "🧩 Toy Simulation":
        toy_mode()
    else:
        real_mode()


if __name__ == "__main__":
    main()
