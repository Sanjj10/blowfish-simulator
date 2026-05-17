# 🔐 Blowfish Algorithm Simulator

An interactive Streamlit app to explore the **Blowfish cipher** — both as an educational Feistel network simulation and as a real encryption/decryption tool.

## Features

| Mode | Description |
|------|-------------|
| 🧩 Toy Simulation | Step-by-step Feistel round visualization (educational, not secure) |
| 🔐 Real Implementation | Actual Blowfish cipher via `pycryptodome` (ECB mode, PKCS#5 padding) |

### Toy Simulation
- Choose number of Feistel rounds (2–8)
- Manual slider or auto-play animation through rounds
- Graphviz diagram of each round's L/R/F(R) flow
- Round summary table

### Real Implementation
- Key: 4–56 bytes (Blowfish spec)
- Encrypt any plaintext and immediately verify decryption
- Shows ciphertext in hex

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/blowfish-simulator.git
cd blowfish-simulator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Tech Stack
- [Streamlit](https://streamlit.io/) — UI framework
- [pycryptodome](https://pycryptodome.readthedocs.io/) — Real Blowfish cipher
- [Graphviz](https://graphviz.org/) — Round diagrams (via `st.graphviz_chart`)

## ⚠️ Disclaimer
The **Toy Simulation** is for educational purposes only and is **not cryptographically secure**. For real-world encryption needs, use established libraries and modern algorithms (AES-GCM, ChaCha20, etc.). ECB mode (used in the Real Implementation) is also not recommended for production use.

## License
MIT
