"""
Aureum Frontiers: Quantitative Risk Infrastructure
Project: Asset-Backed Credit Audit Engine (ABCAE) - Batch Serialization Build
"""

import os
import csv
import requests
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

class AssetBackedCreditAuditEngine:
    def __init__(self, facility_name: str, node_count: int, initial_unit_msrp: float, total_facility_principal: float, facility_term_years: int):
        self.facility_name = facility_name
        self.node_count = node_count
        self.initial_unit_msrp = initial_unit_msrp
        self.total_facility_principal = total_facility_principal
        self.facility_term_years = facility_term_years

    def _generate_batch_metadata(self, base_dir: str) -> tuple:
        """Determines next sequential batch number and generates standardized metadata strings."""
        audit_dir = os.path.join(base_dir, "audits")
        plot_dir = os.path.join(base_dir, "plots")
        
        # Ensure institutional subdirectories exist
        os.makedirs(audit_dir, exist_ok=True)
        os.makedirs(plot_dir, exist_ok=True)

        # Scan folder to calculate next sequential batch number
        existing_files = [f for f in os.listdir(audit_dir) if f.endswith('.csv')]
        batch_num = len(existing_files) + 1
        batch_id = f"batch_{batch_num:03d}"  # Formats to batch_001, batch_002, etc.
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        sanitized_name = self.facility_name.lower().replace(' ', '_')
        
        # Generate correlated filenames
        csv_name = f"{audit_dir}/{sanitized_name}_{batch_id}_{timestamp}_risk_matrix.csv"
        png_name = f"{plot_dir}/{sanitized_name}_{batch_id}_{timestamp}_valuation_curve.png"
        
        return csv_name, png_name, batch_id, timestamp

    def execute_credit_risk_audit(self, live_market_spot: float, historical_index: list, operational_deflator: float = 1.0, base_output_dir: str = "data"):
        """Executes a structural credit risk audit and saves unique batch-serialized CSV/PNG pairs."""
        
        csv_filename, png_filename, batch_id, timestamp = self._generate_batch_metadata(base_output_dir)
        annual_amortization_target = self.total_facility_principal / self.facility_term_years

        print("=" * 115)
        print(f"AUREUM FRONTIERS: ASSET-BACKED CREDIT AUDIT ENGINE (ABCAE)")
        print(f"Underwriting Target: {self.facility_name.upper()}  |  Run Scope: {batch_id.upper()}  |  Recorded: {timestamp}")
        print("=" * 115)
        
        # Part A: Historical Index Parsing
        print("\n[METRIC LAYER A: AUREUM GLOBAL COMPUTE INDEX (AGCI) HISTORICAL LEDGER]")
        print(f"{'TIMESTAMP':<24}{'HISTORICAL UNIT SPOT':<30}{'AGGREGATE COLLATERAL VALUE'}")
        print("-" * 115)
        for point in historical_index:
            past_price = point["nvidia_h100_80gb"]
            past_portfolio_value = self.node_count * past_price
            print(f"{point['timestamp']:<24}${past_price:<29,.2f}${past_portfolio_value:,.2f} ({point['market_context']})")
        print("-" * 115)
        
        # Part B: Future Risk Projection Mapping
        print("\n[METRIC LAYER B: CREDIT EXPOSURE & STRATIFIED RISK MATRIX]")
        print(f"{'TIMELINE':<12}{'UNAMORTIZED PRINCIPAL':<26}{'COLLATERAL MARKET VALUE':<28}{'EQUITY TRAJECTORY GAP':<24}{'RISK LEVEL'}")
        print("-" * 115)

        with open(csv_filename, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=["Batch_ID", "Timestamp", "Timeline_Marker", "Principal_Debt", "Collateral_Market_Value", "Calculated_Equity_Gap", "Risk_Classification"])
            writer.writeheader()

            for year in range(self.facility_term_years + 1):
                principal_remaining = max(0.0, self.total_facility_principal - (annual_amortization_target * year))
                
                if year == 0:
                    unit_valuation = self.initial_unit_msrp
                elif year == 1:
                    unit_valuation = 28500.00
                elif year == 2:
                    unit_valuation = 21000.00
                elif year == 3:
                    unit_valuation = live_market_spot
                else:
                    unit_valuation = live_market_spot * (0.40 ** (year - 3))

                if year > 3:
                    unit_valuation = unit_valuation * operational_deflator

                total_collateral_value = self.node_count * unit_valuation
                equity_gap = principal_remaining - total_collateral_value
                
                if equity_gap > 100000000.00:
                    risk_label = "SYSTEMIC EXPOSURE"
                elif equity_gap > 0:
                    risk_label = "UNDERWATER"
                else:
                    risk_label = "NOMINAL_COVERAGE"

                metrics_payload = {
                    "Batch_ID": batch_id,
                    "Timestamp": timestamp,
                    "Timeline_Marker": f"Year_{year}",
                    "Principal_Debt": round(principal_remaining, 2),
                    "Collateral_Market_Value": round(total_collateral_value, 2),
                    "Calculated_Equity_Gap": round(equity_gap, 2),
                    "Risk_Classification": risk_label
                }
                writer.writerow(metrics_payload)

                display_marker = f"Year {year} (LIVE)" if year == 3 else f"Year {year}"
                print(f"{display_marker:<12}"
                      f"${metrics_payload['Principal_Debt']:<25,.2f}"
                      f"${metrics_payload['Collateral_Market_Value']:<27,.2f}"
                      f"${metrics_payload['Calculated_Equity_Gap']:<23,.2f}"
                      f"{metrics_payload['Risk_Classification']}")

        print("-" * 115)
        print(f" Audit Complete. Correlated tracking files saved successfully:")
        print(f" └──  Structured CSV Data Matrix: {csv_filename}")
        
        self.generate_analytical_chart(csv_filename, png_filename)

    def generate_analytical_chart(self, csv_filepath: str, png_filepath: str):
        years, debt, collateral = [], [], []
        
        with open(csv_filepath, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                years.append(int(row["Timeline_Marker"].split("_")[1]))
                debt.append(float(row["Principal_Debt"]) / 1e6)
                collateral.append(float(row["Collateral_Market_Value"]) / 1e6)

        sns.set_theme(style="whitegrid")
        plt.figure(figsize=(12, 6))
        
        plt.plot(years, debt, label="Outstanding Debt Principal (10-Yr Linear Amortization)", color="#0f2027", linewidth=2.5, linestyle="--")
        plt.plot(years, collateral, label="Realized Collateral Asset Value (AGCI Spot & Decay)", color="#651a14", linewidth=3)
        plt.fill_between(years, debt, collateral, where=([d > c for d, c in zip(debt, collateral)]), color='#651a14', alpha=0.12, label="Unsecured Deficit Exposure Window")

        plt.title(f"Aureum Frontiers Risk Analytics — Structural Duration Mismatch\nFacility Profile: {self.facility_name.upper()}", fontsize=11, fontweight='bold', pad=15)
        plt.xlabel("Facility Operating Timeline (Elapsed Years)", fontsize=10)
        plt.ylabel("Valuation Vector (USD, Millions)", fontsize=10)
        plt.xticks(years)
        plt.xlim(0, self.facility_term_years)
        plt.ylim(0, max(debt) * 1.1)
        plt.legend(loc="upper right", frameon=True, fontsize=9)
        
        plt.savefig(png_filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f" └──  Matching High-Res Visual Chart: {png_filepath}\n")


if __name__ == "__main__":
    AGCI_ENDPOINT_URL = "https://gist.githubusercontent.com/salamander27/b4c2b426b7b91bf5787391a891efadbf/raw/gpu_market_index.json"
    
    try:
        response = requests.get(AGCI_ENDPOINT_URL, timeout=10)
        index_packet = response.json()
        live_spot_metric = index_packet["live_spot_prices"]["nvidia_h100_80gb"]
        historical_dataset = index_packet["historical_index"]
    except Exception:
        live_spot_metric = 12500.00
        historical_dataset = [{"timestamp": "2026-05-16T00:00:00Z", "nvidia_h100_80gb": 12500.00, "market_context": "Static Fallback"}]

    engine = AssetBackedCreditAuditEngine(
        facility_name="Project Hopper Delta Fleet",
        node_count=10000,
        initial_unit_msrp=35000.00,
        total_facility_principal=350000000.00,
        facility_term_years=10
    )
    
    engine.execute_credit_risk_audit(live_market_spot=live_spot_metric, historical_index=historical_dataset, operational_deflator=0.91)