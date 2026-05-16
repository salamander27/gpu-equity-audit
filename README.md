# GPU Asset Equity Gap Simulator

Developed by **Aureum Frontiers Research**. This tool serves as the open-source quantitative layer accompanying our flagship paper: *The $1.5 Trillion Duration Mismatch: Navigating the 36-Month Obsolescence Trap in AI Infrastructure.*

---

## 1. Abstract & The Problem

Institutional lenders, private credit syndicates, and sovereign infrastructure funds are currently underwriting frontier-scale data center builds using traditional **10-to-15-year real estate amortization schedules**. This methodology introduces a systemic "Duration Mismatch" into the capital stack. 

Empirical market data from Q2 2026 demonstrates that the primary revenue-generating asset—high-density enterprise silicon—reaches physical or economic obsolescence within a strict **36-month window**. This aggressive decay is driven by massive generational leaps in performance-per-watt optimization (e.g., the rapid enterprise transition from Hopper architecture to Blackwell and upcoming Rubin platforms).

This simulation engine provides a deterministic model of the **Equity Gap**: the structural delta where outstanding unamortized loan principal completely outpaces the liquidation value of the physical hardware collateral, turning traditional asset-backed infrastructure debt into highly speculative, unsecured exposure.

---

## 2. Mathematical & Financial Framework

The model operates by evaluating the variance between two distinct fiscal lifecycles over a 120-month (10-year) timeline:

1. **Amortization of Debt ($P_t$):** Handled via linear, straight-line principal reduction:
   $$P_t = L_0 \cdot \left(1 - \frac{t}{T}\right)$$
   *Where $L_0$ is initial loan principal, $t$ is elapsed years, and $T$ is the total loan term.*

2. **Market Valuation of Collateral ($C_t$):** Governed by an empirical non-linear decay array based on observed 2026 broker clearing rates:
   $$C_t = N \cdot M_0 \cdot (1 - D_t)$$
   *Where $N$ is GPU node count, $M_0$ is original hardware MSRP, and $D_t$ is the step-down depreciation rate for year $t$.*

The **Equity Gap ($G_t$)** is defined as:
$$G_t = P_t - C_t$$

When $G_t > 0$, the loan asset is structurally **underwater**, signaling severe risk to the senior lender.

---

## 3. Key Technical & Operational Features

* **Live Cloud-Hosted Price Oracle:** Dynamically establishes a secure HTTPS handshake with the *Aureum Frontiers Broker Consensus Index* to fetch real-time secondary market clearing prices, bypassing stale internal static estimates.
* **Deterministic Risk Covenants:** Automatically tracks and flags the exact inflection point ("The Equity Cliff") where collateral coverage drops below safety thresholds.
* **Corporate Workflow Export:** Compiles comprehensive financial health runs into an auditable, timestamped CSV matrix optimized for direct ingestion into institutional risk models or valuation workflows.

---

## 4. Architecture & Data Flow

```mermaid
graph TD
    A[Aureum Frontiers Pricing Oracle Gist] -->|Secure HTTPS JSON Payload| B(equity_audit.py Engine)
    C[User Input Parameters: Principal, Count, Term] --> B
    B --> D{Core Math Engine}
    D -->|Calculate Linear Debt Amortization| E[Principal Remaining]
    D -->|Map 2026 Obsolescence Array| F[Real-World Asset Valuation]
    E & F --> G{Variance Evaluation: Equity Gap}
    G -->|Gap > 0| H[Flag: CRITICAL UNDERWATER]
    G -->|Gap <= 0| I[Flag: NOMINAL]
    H & I --> J[Structured Output Terminal Report]
    H & I --> K[Data Layer: Auditable CSV Matrix]