# When Large Trades Are Not News: Liquidity Tail Risk and Price Discovery

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![Research Paper](https://img.shields.io/badge/Research-Paper-brightgreen)](https://arxiv.org/pdf/2607.01198v1)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)](#)

---

## Overview

This repository contains the Python implementation of the research paper **"When Large Trades Are Not News: Liquidity Tail Risk and Price Discovery"** by **Umut Çetin, Mingwei Lin, and Giulia Livieri**. The paper explores the nuanced dynamics of price discovery in financial markets, particularly focusing on the distinction between large trades driven by private information versus those caused by liquidity shocks. 

The core contribution of the paper lies in modeling **liquidity demand** using heavy-tailed distributions (specifically, Student-$t$ distributions) and analyzing how the tail behavior affects equilibrium price impact, learning rates, and the informativeness of large trades. By introducing the concept of **liquidity tail risk**, the authors provide a deeper understanding of how rare liquidity regimes influence market behavior.

This repository implements the theoretical framework outlined in the paper, including:

- **Simulation of order flows** with informed and uninformed traders.
- **Liquidity tail modeling** using Student-$t$ distributions.
- **Equilibrium characterization** via a fixed-point equation for the marginal-cost schedule.
- **Analysis of price impact** under varying tail indices and liquidity regimes.

---

## How It Works

The implementation captures the key ideas of the paper through the following steps:

### 1. **Order Flow Simulation**
   - The model generates order flows consisting of two components:
     - **Informed demand**: Trades based on private information about the fundamental value.
     - **Uninformed liquidity demand**: Trades driven by liquidity shocks modeled using heavy-tailed Student-$t$ distributions.
   - The aggregate order flow is observed by liquidity suppliers, but its decomposition into informed and uninformed components is hidden.

### 2. **Liquidity Tail Risk**
   - Liquidity demand is modeled with Student-$t$ distributions, where the tail index determines the heaviness of the tails. A lower tail index implies heavier tails, representing rare but extreme liquidity shocks.
   - This tail behavior introduces ambiguity in interpreting large trades, which could either signal private information or be liquidity-driven.

### 3. **Equilibrium Price Impact**
   - The equilibrium price impact is derived using a fixed-point equation for the marginal-cost schedule.
   - Heavy-tailed liquidity demand alters the equilibrium dynamics, flattening and concavifying price impact curves, slowing the rate of learning from order flow, and delaying the decline of adverse-selection premia.

### 4. **Price Discovery**
   - The model studies the asymptotics of large-order impacts and the informativeness of trades under various tail indices.
   - It demonstrates that heavy-tailed liquidity demand slows finite-horizon price discovery, making large trades less informative about fundamental value.

---

## Installation

To run the implementation, you need Python 3.8 or higher. Clone this repository and install the required dependencies:

```bash
git clone https://github.com/your-username/liquidity-tail-risk.git
cd liquidity-tail-risk
pip install -r requirements.txt
```

---

## Usage

The implementation is encapsulated in the Python script `implementation.py`. Below are the instructions for running simulations and analyzing results:

### Running the Script

To execute the simulation and analyze liquidity tail risk, run:

```bash
python implementation.py --tail-index 3 --num-trades 1000 --output results.json
```

#### Command-Line Arguments:
- `--tail-index`: Specifies the tail index for the Student-$t$ distribution of liquidity demand. Lower values represent heavier tails (default: `3`).
- `--num-trades`: The number of trades to simulate in the order flow (default: `1000`).
- `--output`: Path to save the simulation results in JSON format (default: `results.json`).

### Example Output
After running the script, the output file will contain the following:
- Simulated order flows (informed and uninformed components).
- Equilibrium price impact curves.
- Metrics for price discovery efficiency and adverse-selection premia.

### Visualizing Results
Use the provided Jupyter Notebook `visualization.ipynb` to plot and analyze the results. Run the notebook:

```bash
jupyter notebook visualization.ipynb
```

The notebook includes:
- Visualization of order flow distributions.
- Price impact curves under different tail indices.
- Analysis of price discovery dynamics.

---

## Project Structure

```
liquidity-tail-risk/
├── implementation.py       # Main Python script for the simulation
├── visualization.ipynb     # Jupyter Notebook for result visualization
├── requirements.txt        # Required Python dependencies
├── README.md               # Project documentation
```

---

## Key Insights from the Paper

1. **Liquidity Tail Risk**: The tail index of liquidity demand fundamentally alters how large trades are interpreted in the market.
2. **Price Impact Dynamics**: Heavy-tailed liquidity demand flattens price impact curves and slows the rate of learning from order flow.
3. **Market Implications**: Liquidity tail risk is a critical state variable that influences market impact, spread resilience, and price discovery efficiency.

---

## Contributing

Contributions are welcome! If you'd like to improve the implementation, add features, or fix bugs, please open an issue or submit a pull request.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## References

- Umut Çetin, Mingwei Lin, Giulia Livieri. *When large trades are not news: Liquidity tail risk and price discovery*. [arXiv:2607.01198v1](https://arxiv.org/pdf/2607.01198v1)

---

## Contact

For questions or collaboration opportunities, feel free to reach out via GitHub Issues or email at [your-email@example.com].