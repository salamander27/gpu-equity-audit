"""
Aureum Frontiers: Quantitative Risk Infrastructure
Project: GPU Asset Equity Gap Simulator 
Description: Evaluates unamortized debt structures against time-series data
             and automatically exports high-fidelity analytical risk charts.
"""

import os
import csv
import requests
import matplotlib.pyplot as plt
import seaborn as sns

class UpgradedGPUEquitySimulator:
    def __init__(self, cluster_name: str, gpu_count: int, initial_msrp: float, loan_amount: float, loan_term_years: int):
        self.cluster_name = cluster_name
        self.gpu_count = gpu_count
        self.initial_msrp = initial_msrp
        self.loan_amount = loan_amount
        self.loan_term_years = loan_term_years
        self.base_depreciation_rates = [0.00, 0.15, 0.35, 0.65, 0.80, 0.85, 0.90, 0.92, 0.95, 0.97, 0.99]

    def execute_lifecycle_projection(self, live_price: float, historical_data: list, output_dir: str = "data"):
        """Calculates financial risk matrices and exports structured CSV data."""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        csv_filename = f"{output_dir}/{self.cluster_name.lower().replace(' ', '_')}_historical_live_matrix.csv"
        amortization_per_year = self.loan_amount / self.loan_term_years

        print("=" * 90)
        print(f"AUREUM FRONTIERS: TIME-SERIES RISK MATRIX ENGINE")
        print(f"Target Infrastructure Cluster Asset Profile: {self.cluster_name.upper()}")
        print("=" * 90)
        
        print("\n[PART A: HISTORICAL BENCHMARK RECORDED RUNS]")
        print(f"{'TIMESTAMP':<24}{'HISTORICAL ASSUMED SPOT':<30}{'PORTFOLIO COLLATERAL VALUE'}")
        print("-" * 90)
        for data_point in historical_data:
            past_price = data_point["nvidia_h100_80gb"]
            past_total_value = self.gpu_count * past_price
            print(f"{data_point['timestamp']:<24}${past_price:<29,.2f}${past_total_value:,.2f} ({data_point['market_context']})")
        print("-" * 90)
        
        print("\n[PART B: LIVE SPECTRAL PROJECTION AND UNDERWRITING DECAY MATRIX]")
        print(f"{'YEAR':<6}{'OUTSTANDING DEBT':<22}{'REAL COLLATERAL VALUE':<24}{'EQUITY TRAJECTORY GAP':<22}{'RISK METRIC'}")
        print("-" * 90)

        with open(csv_filename, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=["Timeline_Marker", "Principal_Debt", "Collateral_Market_Value", "Calculated_Equity_Gap", "Risk_Classification"])
            writer.writeheader()

            for year in range(self.loan_term_years + 1):
                principal_remaining = max(0.0, self.loan_amount - (amortization_per_year * year))
                
                if year == 0:
                    current_unit_value = self.initial_msrp
                elif year == 1:
                    current_unit_value = 28500.00
                elif year == 2:
                    current_unit_value = 21000.00
                elif year == 3:
                    current_unit_value = live_price
                else:
                    decay_factor = 0.40 ** (year - 3)
                    current_unit_value = live_price * decay_factor

                total_collateral_value = self.gpu_count * current_unit_value
                equity_gap = principal_remaining - total_collateral_value
                
                status = "SYSTEMIC EXPOSURE" if equity_gap > 100000000.00 else ("UNDERWATER" if equity_gap > 0 else "NOMINAL_COVERAGE")

                metrics_payload = {
                    "Timeline_Marker": f"Year_{year}",
                    "Principal_Debt": round(principal_remaining, 2),
                    "Collateral_Market_Value": round(total_collateral_value, 2),
                    "Calculated_Equity_Gap": round(equity_gap, 2),
                    "Risk_Classification": status
                }
                writer.writerow(metrics_payload)

                timeline_display = f"Year {year} (LIVE)" if year == 3 else f"Year {year}"
                print(f"{timeline_display:<10}"
                      f"${metrics_payload['Principal_Debt']:<21,.2f}"
                      f"${metrics_payload['Collateral_Market_Value']:<23,.2f}"
                      f"${metrics_payload['Calculated_Equity_Gap']:<21,.2f}"
                      f"{metrics_payload['Risk_Classification']}")

        print("-" * 90)
        print(f"Audit CSV Matrix Recorded at: {csv_filename}")
        
        # Trigger the visualization engine using the newly saved CSV
        self.generate_visual_chart(csv_filename, output_dir)

    def generate_visual_chart(self, csv_filepath: str, output_dir: str):
        """Parses simulation data to export a publication-ready line graph."""
        years, debt, collateral = [], [], []
        
        with open(csv_filepath, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                years.append(int(row["Timeline_Marker"].split("_")[1]))
                debt.append(float(row["Principal_Debt"]) / 1e6)          # Standardize to millions
                collateral.append(float(row["Collateral_Market_Value"]) / 1e6)

        # Apply high-credibility institutional styling
        sns.set_theme(style="whitegrid")
        plt.figure(figsize=(12, 6.5))
        
        # Plot structural vectors
        plt.plot(years, debt, label="Outstanding Debt Principal (10-Yr Linear Amortization)", color="#1b4332", linewidth=2.5, linestyle="--")
        plt.plot(years, collateral, label="Realized Collateral Fleet Value (Market Spot & Decay)", color="#b7094c", linewidth=3)
        
        # Shading the risk territory (The Equity Gap)
        plt.fill_between(years, debt, collateral, where=([d > c for d, c in zip(debt, collateral)]), 
                         color='#b7094c', alpha=0.12, label="Systemic Risk Zone (Collateral Deficit)")

        # Typographical fine-tuning
        plt.title(f"GPU Asset Equity Gap Simulator — Financial Risk Trajectory\nPortfolio: {self.cluster_name.upper()}", fontsize=13, fontweight='bold', pad=15, color="#1a1a1a")
        plt.xlabel("Facility Lifecycle (Elapsed Asset Years)", fontsize=11, labelpad=10)
        plt.ylabel("Asset & Debt Valuation (USD, Millions)", fontsize=11, labelpad=10)
        plt.xticks(years)
        plt.xlim(0, self.loan_term_years)
        plt.ylim(0, max(debt) * 1.1)
        plt.legend(loc="upper right", frameon=True, facecolor="#ffffff", edgecolor="#e0e0e0", fontsize=10)
        
        # Save high-resolution file for presentation layers
        chart_filename = f"{output_dir}/{self.cluster_name.lower().replace(' ', '_')}_equity_cliff.png"
        plt.savefig(chart_filename, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Graphical Risk Matrix Generated successfully at: {chart_filename}\n")


if __name__ == "__main__":
  
    RAW_ORACLE_GIST_URL = "https://gist.githubusercontent.com/salamander27/b4c2b426b7b91bf5787391a891efadbf/raw/bd692080e7e1ec3a531b29a4312e0780eefab2ca/gpu_market_index.json"
    print("Initiating cryptographic connection to Aureum Frontiers Cloud Oracle...")
    try:
        response = requests.get(RAW_ORACLE_GIST_URL, timeout=10)
        payload = response.json()
        
        live_spot_h100 = payload["live_spot_prices"]["nvidia_h100_80gb"]
        historical_records = payload["historical_index"]
        timestamp = payload["metadata"]["last_updated_utc"]
        
        print(f"Network Connection Verified. Sync Time: {timestamp}")
    except Exception as e:
        print(f"Network sync failure ({e}). Defaulting to structural static profiles.")
        live_spot_h100 = 12500.00
        historical_records = [{"timestamp": "2026-05-16T00:00:00Z", "nvidia_h100_80gb": 12500.00, "market_context": "Fallback Static"}]

    simulator = UpgradedGPUEquitySimulator(
        cluster_name="Project Hopper Delta Fleet",
        gpu_count=10000,
        initial_msrp=35000.00,
        loan_amount=350000000.00,
        loan_term_years=10
    )
    
    simulator.execute_lifecycle_projection(live_price=live_spot_h100, historical_data=historical_records)