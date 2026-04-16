#!/usr/bin/env python3
"""
Client Monitoring Engine
Detects compliance impact and generates upsell recommendations
"""

import json
from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Client:
    """Client data model"""
    name: str
    mrr: float
    services: List[str]
    industry: str
    volume: str  # 'low', 'medium', 'high'
    compliance_level: str  # 'basic', 'standard', 'advanced'


@dataclass
class ComplianceRule:
    """Compliance rule model"""
    id: str
    name: str
    description: str
    affected_industries: List[str]
    required_services: List[str]
    severity: str  # 'low', 'medium', 'high', 'critical'


@dataclass
class Recommendation:
    """Upsell recommendation model"""
    client: str
    impact: str
    recommendation: str
    estimated_mrr_increase: str
    priority: str
    reasoning: str


class ClientMonitor:
    """Main client monitoring engine"""

    def __init__(self):
        self.clients = []
        self.compliance_rules = []
        self.recommendations = []

    def load_clients(self, clients_data: List[Dict] = None):
        """Load clients from data or use default mock data"""
        if clients_data:
            self.clients = [Client(**client) for client in clients_data]
        else:
            # Default mock clients
            self.clients = [
                Client(
                    name="Razorpay",
                    mrr=15000,
                    services=["OCR", "Face Match"],
                    industry="fintech",
                    volume="high",
                    compliance_level="standard"
                ),
                Client(
                    name="CRED",
                    mrr=8000,
                    services=["OCR"],
                    industry="fintech",
                    volume="medium",
                    compliance_level="basic"
                ),
                Client(
                    name="PhonePe",
                    mrr=25000,
                    services=["OCR", "Liveness", "Face Match"],
                    industry="fintech",
                    volume="high",
                    compliance_level="advanced"
                ),
                Client(
                    name="PolicyBazaar",
                    mrr=12000,
                    services=["OCR"],
                    industry="insurance",
                    volume="high",
                    compliance_level="standard"
                ),
                Client(
                    name="Paytm",
                    mrr=30000,
                    services=["OCR", "Liveness"],
                    industry="fintech",
                    volume="high",
                    compliance_level="advanced"
                ),
                Client(
                    name="BankBazaar",
                    mrr=5000,
                    services=["OCR"],
                    industry="fintech",
                    volume="low",
                    compliance_level="basic"
                ),
                Client(
                    name="Acko",
                    mrr=7000,
                    services=["OCR", "Face Match"],
                    industry="insurance",
                    volume="medium",
                    compliance_level="standard"
                ),
            ]

    def load_compliance_rules(self, rules_data: List[Dict] = None):
        """Load compliance rules or use defaults"""
        if rules_data:
            self.compliance_rules = [ComplianceRule(**rule) for rule in rules_data]
        else:
            # Default compliance rules
            self.compliance_rules = [
                ComplianceRule(
                    id="RBI_2024_KYC",
                    name="RBI Enhanced KYC Guidelines 2024",
                    description="New KYC rules require stronger verification including liveness detection",
                    affected_industries=["fintech", "banking", "insurance"],
                    required_services=["OCR", "Liveness"],
                    severity="critical"
                ),
                ComplianceRule(
                    id="IRDAI_2024_VERIFY",
                    name="IRDAI Customer Verification Update",
                    description="Insurance companies must implement face matching for policy issuance",
                    affected_industries=["insurance"],
                    required_services=["OCR", "Face Match"],
                    severity="high"
                ),
                ComplianceRule(
                    id="SEBI_2024_DEMAT",
                    name="SEBI Demat Account Opening Rules",
                    description="Enhanced verification for demat account opening",
                    affected_industries=["fintech", "investment"],
                    required_services=["OCR", "Liveness", "Face Match"],
                    severity="high"
                ),
            ]

    def detect_compliance_impact(self) -> List[Dict]:
        """Detect which clients are impacted by compliance rules"""
        impacted = []

        for client in self.clients:
            for rule in self.compliance_rules:
                # Check if client's industry is affected
                if client.industry not in rule.affected_industries:
                    continue

                # Check if client has all required services
                missing_services = [
                    service for service in rule.required_services
                    if service not in client.services
                ]

                if missing_services:
                    impacted.append({
                        "client": client.name,
                        "rule": rule.name,
                        "severity": rule.severity,
                        "missing_services": missing_services,
                        "current_compliance": client.compliance_level,
                        "description": rule.description
                    })

        return impacted

    def generate_upsell_recommendations(self) -> List[Recommendation]:
        """Generate upsell recommendations based on usage patterns"""
        recommendations = []

        for client in self.clients:
            # Rule 1: OCR without Liveness → Suggest Liveness
            if "OCR" in client.services and "Liveness" not in client.services:
                mrr_increase = self._calculate_mrr_increase(client, "Liveness")
                priority = "high" if client.volume == "high" else "medium"

                recommendations.append(Recommendation(
                    client=client.name,
                    impact="New KYC rules require stronger verification with liveness detection",
                    recommendation="Add Liveness Detection",
                    estimated_mrr_increase=f"${mrr_increase:,}",
                    priority=priority,
                    reasoning="Client uses OCR but lacks liveness verification, required by RBI guidelines"
                ))

            # Rule 2: Scaling (high volume) without Face Match → Suggest Face Match
            if client.volume == "high" and "Face Match" not in client.services:
                mrr_increase = self._calculate_mrr_increase(client, "Face Match")

                recommendations.append(Recommendation(
                    client=client.name,
                    impact="High transaction volume detected - Face matching can improve fraud prevention",
                    recommendation="Add Face Match",
                    estimated_mrr_increase=f"${mrr_increase:,}",
                    priority="high",
                    reasoning="High-volume client would benefit from enhanced security and compliance"
                ))

            # Rule 3: Fintech with only basic compliance → Upgrade to advanced
            if client.industry == "fintech" and client.compliance_level == "basic":
                mrr_increase = self._calculate_mrr_increase(client, "Compliance Upgrade")

                recommendations.append(Recommendation(
                    client=client.name,
                    impact="Fintech regulations require enhanced verification standards",
                    recommendation="Upgrade to Advanced Compliance Package",
                    estimated_mrr_increase=f"${mrr_increase:,}",
                    priority="critical",
                    reasoning="Basic compliance insufficient for fintech industry standards"
                ))

            # Rule 4: Insurance without Face Match
            if client.industry == "insurance" and "Face Match" not in client.services:
                mrr_increase = self._calculate_mrr_increase(client, "Face Match")

                recommendations.append(Recommendation(
                    client=client.name,
                    impact="IRDAI requires face matching for policy issuance verification",
                    recommendation="Add Face Match",
                    estimated_mrr_increase=f"${mrr_increase:,}",
                    priority="high",
                    reasoning="Regulatory requirement for insurance industry"
                ))

            # Rule 5: High MRR clients missing any service → Full suite upsell
            if client.mrr > 20000:
                all_services = ["OCR", "Liveness", "Face Match"]
                missing = [s for s in all_services if s not in client.services]

                if missing:
                    mrr_increase = self._calculate_mrr_increase(client, "Full Suite")

                    recommendations.append(Recommendation(
                        client=client.name,
                        impact="Enterprise clients benefit from complete verification suite",
                        recommendation=f"Add {', '.join(missing)} for complete coverage",
                        estimated_mrr_increase=f"${mrr_increase:,}",
                        priority="medium",
                        reasoning=f"High-value client missing: {', '.join(missing)}"
                    ))

        self.recommendations = recommendations
        return recommendations

    def _calculate_mrr_increase(self, client: Client, service_type: str) -> int:
        """Calculate estimated MRR increase based on client profile"""
        base_increases = {
            "Liveness": 3000,
            "Face Match": 4000,
            "Compliance Upgrade": 5000,
            "Full Suite": 8000,
        }

        base = base_increases.get(service_type, 3000)

        # Adjust based on volume
        volume_multiplier = {
            "low": 0.5,
            "medium": 1.0,
            "high": 1.5
        }

        # Adjust based on current MRR (bigger clients = bigger increases)
        if client.mrr > 20000:
            base *= 1.3
        elif client.mrr > 10000:
            base *= 1.1

        return int(base * volume_multiplier.get(client.volume, 1.0))

    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive monitoring report"""
        compliance_impact = self.detect_compliance_impact()
        upsell_recommendations = self.generate_upsell_recommendations()

        # Calculate totals
        total_potential_mrr = sum(
            int(rec.estimated_mrr_increase.replace('$', '').replace(',', ''))
            for rec in upsell_recommendations
        )

        report = {
            "generated_at": datetime.now().isoformat(),
            "summary": {
                "total_clients": len(self.clients),
                "clients_impacted_by_compliance": len(set(c["client"] for c in compliance_impact)),
                "total_recommendations": len(upsell_recommendations),
                "total_potential_mrr_increase": f"${total_potential_mrr:,}",
            },
            "compliance_impact": compliance_impact,
            "upsell_recommendations": [asdict(rec) for rec in upsell_recommendations],
        }

        return report

    def export_json(self, filename: str = "client_monitoring_report.json"):
        """Export report to JSON file"""
        report = self.generate_report()
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"✅ Report exported to {filename}")
        return filename

    def print_recommendations(self):
        """Print recommendations in readable format"""
        print("\n" + "="*80)
        print("CLIENT MONITORING REPORT")
        print("="*80 + "\n")

        # Summary
        report = self.generate_report()
        summary = report["summary"]

        print("📊 SUMMARY")
        print(f"  Total Clients: {summary['total_clients']}")
        print(f"  Compliance Impacted: {summary['clients_impacted_by_compliance']}")
        print(f"  Recommendations: {summary['total_recommendations']}")
        print(f"  Potential MRR Increase: {summary['total_potential_mrr_increase']}")
        print()

        # Compliance Impact
        if report["compliance_impact"]:
            print("⚠️  COMPLIANCE IMPACT")
            print("-" * 80)
            for impact in report["compliance_impact"]:
                print(f"\n  Client: {impact['client']}")
                print(f"  Rule: {impact['rule']}")
                print(f"  Severity: {impact['severity'].upper()}")
                print(f"  Missing: {', '.join(impact['missing_services'])}")
            print()

        # Recommendations
        if report["upsell_recommendations"]:
            print("💡 UPSELL RECOMMENDATIONS")
            print("-" * 80)

            # Sort by priority
            priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
            sorted_recs = sorted(
                report["upsell_recommendations"],
                key=lambda x: priority_order.get(x["priority"], 99)
            )

            for rec in sorted_recs:
                print(f"\n  🎯 {rec['client']}")
                print(f"     Priority: {rec['priority'].upper()}")
                print(f"     Impact: {rec['impact']}")
                print(f"     Recommendation: {rec['recommendation']}")
                print(f"     Est. MRR Increase: {rec['estimated_mrr_increase']}")
                print(f"     Reasoning: {rec['reasoning']}")

        print("\n" + "="*80 + "\n")


def main():
    """Main execution function"""
    print("🚀 Starting Client Monitoring Engine...\n")

    # Initialize monitor
    monitor = ClientMonitor()

    # Load data
    print("📥 Loading clients and compliance rules...")
    monitor.load_clients()
    monitor.load_compliance_rules()
    print(f"✅ Loaded {len(monitor.clients)} clients")
    print(f"✅ Loaded {len(monitor.compliance_rules)} compliance rules\n")

    # Generate and print report
    monitor.print_recommendations()

    # Export to JSON
    filename = monitor.export_json()

    # Return report for programmatic use
    return monitor.generate_report()


if __name__ == "__main__":
    report = main()
