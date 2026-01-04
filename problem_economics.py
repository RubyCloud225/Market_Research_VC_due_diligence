import os
from dotenv import load_dotenv
import requests
import numpy as np
import pandas as pd
from datetime import datetime, timedelta


class ProblemEconomicsDataFetcher:
    def __init__(self):
        # Load environment variables
        load_dotenv()
        self.global_financials_api_key = os.getenv("GLOBAL_FINANCIALS_API_KEY")
        self.statista_api_key = os.getenv("STATISTA_API_KEY")
        self.pitchbook_api_key = os.getenv("PITCHBOOK_API_KEY")
        self.cb_insights_api_key = os.getenv("CB_INSIGHTS_API_KEY")
        self.crunchbase_api_key = os.getenv("CRUNCHBASE_API_KEY")
        self.aws_api_key = os.getenv("AWS_API_KEY")
        self.gcp_api_key = os.getenv("GCP_API_KEY")
        self.azure_api_key = os.getenv("AZURE_API_KEY")
        # Add other API keys as needed

    def get_current_workflow_costs(self, company_id):
        """
        Fetch spend on existing workflows via Global Financials API.
        Args:
            company_id: Identifier for the company in the financials API.
        Returns:
            Cost estimate or None.
        """
        # Use self.global_financials_api_key for authentication
        if not self.global_financials_api_key:
            raise ValueError("Global Financials API key not set in environment variables.")
            return None
        url = self.global_financials_api_key  # Placeholder for actual API endpoint
        headers = {"Authorization": f"Bearer {self.global_financials_api_key}", "Content-Type": "application/json"}
        try:
            response = requests.get(url, headers=headers, params={"company_id": company_id}, timeout=10)
            if response.status_code == 200:
                data = response.json()
                # Parse and return the relevant cost data
                financials = data.get('financials', {})
                rnd_spend = None
                for item in financials.get('expenses', []):
                    if item.get('category') == 'R&D':
                        rnd_spend = item.get('amount')
                        break
                if rnd_spend is None:
                    print(f"R&D spend data not found for company_id={company_id}")
                    return None
                return float(rnd_spend)
            
        except requests.RequestException as e:
            print(f"Request failed: {e}")
            return None

    def get_failure_inefficiency_costs(self, sector):
        """
        Estimate the cost impact of errors/delays from industry inefficiencies.
        This includes opportunity cost (lost revenue) plus recovery costs.

        Args:
            sector (str): Industry sector string.

        Returns:
            dict: {
                'inefficiency_cost': float,  # Estimated total inefficiency cost
                'details': dict,              # Breakdown of components
                'trend': pd.Series           # Simulated time series of inefficiency cost trend
            }

        Data Required:
            - average_daily_revenue (float): average revenue per day for the sector/company
            - average_delay_days (float): average downtime or delay days per failure event
            - average_recovery_cost (float): average cost of recovery or mitigation per failure
            - historical_inefficiency_costs (list or np.array): time series data of past inefficiency costs

        This method uses average values as placeholders and generates a simple time series trend
        to illustrate inefficiency cost changes over the last 12 months.
        """
        # Placeholder average values per sector - should be replaced with real data
        sector_data = {
            'Pharma': {
                'average_daily_revenue': 5e6,       # $5 million/day
                'average_delay_days': 10,           # 10 days average delay
                'average_recovery_cost': 2e6,       # $2 million per failure
            },
            'Finance': {
                'average_daily_revenue': 8e6,       # $8 million/day
                'average_delay_days': 5,
                'average_recovery_cost': 1.5e6,
            },
            'Defense': {
                'average_daily_revenue': 10e6,
                'average_delay_days': 15,
                'average_recovery_cost': 3e6,
            },
            'Energy': {
                'average_daily_revenue': 4e6,
                'average_delay_days': 7,
                'average_recovery_cost': 1e6,
            },
            'Aerospace': {
                'average_daily_revenue': 6e6,
                'average_delay_days': 8,
                'average_recovery_cost': 2.5e6,
            }
        }

        if sector not in sector_data:
            print(f"Sector '{sector}' data not available. Using default placeholder values.")
            data = {
                'average_daily_revenue': 1e6,
                'average_delay_days': 7,
                'average_recovery_cost': 1e6,
            }
        else:
            data = sector_data[sector]

        # Calculate opportunity cost
        opportunity_cost = data['average_daily_revenue'] * data['average_delay_days']

        # Total inefficiency cost
        inefficiency_cost = opportunity_cost + data['average_recovery_cost']

        # Generate a simulated monthly time series for last 12 months
        np.random.seed(42)  # For reproducible example
        months = pd.date_range(end=datetime.today(), periods=12, freq='M')

        base_cost = inefficiency_cost
        # Simulate trend with some noise
        trend_values = base_cost * (1 + 0.05 * np.sin(np.linspace(0, 2 * np.pi, 12)))
        noise = np.random.normal(0, base_cost * 0.05, 12)
        inefficiency_trend = trend_values + noise
        inefficiency_trend = pd.Series(inefficiency_trend, index=months).clip(min=0)  # no negative costs

        details = {
            'opportunity_cost': opportunity_cost,
            'recovery_cost': data['average_recovery_cost'],
            'average_daily_revenue': data['average_daily_revenue'],
            'average_delay_days': data['average_delay_days']
        }

        return {
            'inefficiency_cost': inefficiency_cost,
            'details': details,
            'trend': inefficiency_trend
        }
    
    def get_market_size_and_growth(self, sector):
        """
        Fetch Total Addressable Market (TAM) and Compound Annual Growth Rate (CAGR) by sector.

        Args:
            sector (str): Industry sector string, e.g., 'Pharma', 'Finance'.

        Returns:
            dict: {
                'TAM': float or None,     # Total market size in dollars
                'CAGR': float or None,    # Growth rate as a decimal (e.g., 0.07 for 7%)
                'source': str             # Source of the data
            }
        """
        if not self.statista_api_key:
            print("Statista API key not set in environment variables.")
            return {'TAM': None, 'CAGR': None, 'source': None}

        # Example endpoint and params - you'll need to adapt based on Statista's actual API docs
        api_url = "https://api.statista.com/v1/markets"  # hypothetical endpoint
        headers = {
            "Authorization": f"Bearer {self.statista_api_key}",
            "Accept": "application/json"
        }

        params = {
            "sector": sector
        }

        try:
            response = requests.get(api_url, headers=headers, params=params, timeout=10)
            if response.status_code != 200:
                print(f"Failed to fetch market data: HTTP {response.status_code} - {response.text}")
                return {'TAM': None, 'CAGR': None, 'source': None}

            data = response.json()

            # Parsing depends on API response format
            # Example assumed keys - adapt as needed
            tam = data.get("total_addressable_market")
            cagr = data.get("compound_annual_growth_rate")
            source = data.get("source") or "Statista API"

            return {
                'TAM': float(tam) if tam else None,
                'CAGR': float(cagr) if cagr else None,
                'source': source
            }

        except Exception as e:
            print(f"Exception when calling Statista API: {e}")
        return {'TAM': None, 'CAGR': None, 'source': None}

    def get_adoption_roi_timeframe(self, customer_segment):
        """
        Fetch or estimate time to ROI from internal data or customer interviews.

        Args:
            customer_segment (str): Customer segment or archetype name.

        Returns:
            dict: {
                'roi_timeframe_months': int or None,  # Estimated months to ROI
                'confidence_level': str,               # e.g., 'High', 'Medium', 'Low'
                'notes': str                          # Any supporting info or assumptions
            }
        """
        # Placeholder data - replace with real survey or pilot data
        roi_data = {
            'Pharma Computational Scientist': {'roi_timeframe_months': 12, 'confidence_level': 'Medium',
                                               'notes': 'Based on advisor estimates and similar pilot projects.'},
            'Quantum Research Lead': {'roi_timeframe_months': 18, 'confidence_level': 'Low',
                                      'notes': 'Longer adoption due to technical complexity.'},
            'Quantitative Trading Lead': {'roi_timeframe_months': 6, 'confidence_level': 'High',
                                          'notes': 'Fast adoption due to competitive urgency.'},
            'Defense Program Manager': {'roi_timeframe_months': 24, 'confidence_level': 'Low',
                                        'notes': 'Long procurement and compliance cycles.'},
            'Energy R&D Director': {'roi_timeframe_months': 12, 'confidence_level': 'Medium',
                                   'notes': 'Moderate adoption speed depending on regulatory factors.'}
        }

        result = roi_data.get(customer_segment)
        if result is None:
            print(f"No ROI timeframe data available for customer segment '{customer_segment}'.")
            return {'roi_timeframe_months': None, 'confidence_level': 'Unknown', 'notes': ''}

        return result

    def get_cost_breakdown(self, cloud_provider, service_type, usage_hours=1000):
        """
        Fetch or estimate cost components via cloud provider pricing APIs or static rates.

        Args:
            cloud_provider (str): One of 'aws', 'gcp', 'azure'.
            service_type (str): Type of service e.g. 'hpc', 'compute', 'storage'.
            usage_hours (int): Estimated number of usage hours per period.

        Returns:
            dict: {
                'compute_cost': float,
                'storage_cost': float,
                'labor_cost': float,
                'infrastructure_cost': float,
                'total_cost': float
            }
        """
        # Placeholder static pricing rates (per hour or flat)
        pricing = {
            'aws': {'hpc': 4.0, 'compute': 3.0, 'storage': 0.10},
            'gcp': {'hpc': 3.8, 'compute': 2.8, 'storage': 0.09},
            'azure': {'hpc': 4.2, 'compute': 3.2, 'storage': 0.11}
        }

        if cloud_provider not in pricing or service_type not in pricing[cloud_provider]:
            print(f"Pricing data not available for {cloud_provider} {service_type}.")
            return None

        compute_rate = pricing[cloud_provider][service_type]
        compute_cost = compute_rate * usage_hours

        # Placeholder labor and infra costs (could be replaced by internal data or APIs)
        labor_cost = 50000  # Example: $50k per period
        infrastructure_cost = 20000  # Example: $20k per period

        total_cost = compute_cost + labor_cost + infrastructure_cost

        return {
            'compute_cost': compute_cost,
            'storage_cost': 0,  # Not included here, add if needed
            'labor_cost': labor_cost,
            'infrastructure_cost': infrastructure_cost,
            'total_cost': total_cost
        }

    def get_economic_impact_scenarios(self, inputs):
        """
        Build modeled cost savings and risk scenarios using input data.

        Args:
            inputs (dict): Should include keys like:
                - 'workflow_cost' (float)
                - 'failure_cost' (float)
                - 'adoption_roi_months' (int)
                - 'market_growth_rate' (float)
                - 'price_point' (float)
                - etc.

        Returns:
            dict: {
                'best_case': dict,
                'expected_case': dict,
                'worst_case': dict
            }
        """
        workflow_cost = inputs.get('workflow_cost', 0)
        failure_cost = inputs.get('failure_cost', 0)
        adoption_roi_months = inputs.get('adoption_roi_months', 12)
        market_growth_rate = inputs.get('market_growth_rate', 0.05)
        price_point = inputs.get('price_point', 1000000)

        # Define scenarios as multipliers or factors
        scenarios = {
            'best_case': {
                'adoption_rate': 0.7,
                'cost_savings_factor': 0.6,
                'revenue_multiplier': 1.2
            },
            'expected_case': {
                'adoption_rate': 0.4,
                'cost_savings_factor': 0.4,
                'revenue_multiplier': 1.0
            },
            'worst_case': {
                'adoption_rate': 0.1,
                'cost_savings_factor': 0.2,
                'revenue_multiplier': 0.7
            }
        }

        results = {}

        for scenario_name, scenario in scenarios.items():
            adoption = scenario['adoption_rate']
            savings = (workflow_cost + failure_cost) * scenario['cost_savings_factor']
            revenue = price_point * adoption * scenario['revenue_multiplier']

            net_impact = savings + revenue  # Simple sum; refine as needed

            results[scenario_name] = {
                'adoption': adoption,
                'cost_savings': savings,
                'projected_revenue': revenue,
                'net_impact': net_impact
            }

        return results


if __name__ == "__main__":
    fetcher = ProblemEconomicsDataFetcher()

    roi = fetcher.get_adoption_roi_timeframe("Pharma Computational Scientist")
    print("Adoption ROI timeframe:", roi)

    cost_breakdown = fetcher.get_cost_breakdown(cloud_provider="aws", service_type="hpc", usage_hours=1500)
    print("Cost breakdown:", cost_breakdown)

    economic_impact = fetcher.get_economic_impact_scenarios({
        'workflow_cost': 1_000_000,
        'failure_cost': 2_000_000,
        'adoption_roi_months': 12,
        'market_growth_rate': 0.07,
        'price_point': 1_500_000
    })
    print("Economic impact scenarios:", economic_impact)