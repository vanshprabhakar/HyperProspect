#!/usr/bin/env python3
"""
Integrated Compliance Monitoring System
Combines compliance updates with client impact analysis
"""

import json
from compliance_updater import ComplianceUpdater
from client_monitor import ClientMonitor


def integrated_analysis():
    """
    Run integrated analysis:
    1. Check for compliance updates
    2. Analyze impact on clients
    3. Generate recommendations
    """
    print("="*80)
    print("INTEGRATED COMPLIANCE & CLIENT MONITORING SYSTEM")
    print("="*80 + "\n")

    # Step 1: Check for compliance updates
    print("STEP 1: Checking Compliance Updates")
    print("-" * 80)
    updater = ComplianceUpdater()
    compliance_changes = updater.run_update_cycle()
    print()

    # Step 2: Analyze client impact
    print("STEP 2: Analyzing Client Impact")
    print("-" * 80)
    monitor = ClientMonitor()
    monitor.load_clients()
    monitor.load_compliance_rules()

    # Update compliance rules based on changes
    if compliance_changes:
        print(f"📋 Incorporating {len(compliance_changes)} compliance changes into analysis...")

    impacted_clients = monitor.detect_compliance_impact()
    recommendations = monitor.generate_upsell_recommendations()
    print(f"✅ Analyzed {len(monitor.clients)} clients")
    print(f"✅ Found {len(impacted_clients)} compliance impacts")
    print(f"✅ Generated {len(recommendations)} recommendations\n")

    # Step 3: Generate integrated report
    print("STEP 3: Generating Integrated Report")
    print("-" * 80)

    integrated_report = {
        "compliance_updates": {
            "total_changes": len(compliance_changes),
            "new_rules": len([c for c in compliance_changes if c.type == "new"]),
            "updated_rules": len([c for c in compliance_changes if c.type == "updated"]),
            "changes": [
                {
                    "change": c.change,
                    "industry": c.industry,
                    "impact": c.impact,
                    "severity": c.severity
                }
                for c in compliance_changes
            ]
        },
        "client_impact": {
            "total_clients": len(monitor.clients),
            "impacted_clients": len(set(i['client'] for i in impacted_clients)),
            "total_recommendations": len(recommendations),
            "potential_mrr_increase": sum(
                int(rec.estimated_mrr_increase.replace('$', '').replace(',', ''))
                for rec in recommendations
            ),
            "high_priority_actions": [
                {
                    "client": rec.client,
                    "recommendation": rec.recommendation,
                    "impact": rec.impact,
                    "mrr_increase": rec.estimated_mrr_increase
                }
                for rec in recommendations
                if rec.priority in ["critical", "high"]
            ]
        }
    }

    # Save integrated report
    with open('integrated_report.json', 'w') as f:
        json.dump(integrated_report, f, indent=2)

    print("✅ Integrated report generated\n")

    # Print summary
    print("="*80)
    print("INTEGRATED ANALYSIS SUMMARY")
    print("="*80 + "\n")

    print("📊 COMPLIANCE UPDATES:")
    print(f"   • Total Changes: {integrated_report['compliance_updates']['total_changes']}")
    print(f"   • New Rules: {integrated_report['compliance_updates']['new_rules']}")
    print(f"   • Updated Rules: {integrated_report['compliance_updates']['updated_rules']}\n")

    print("👥 CLIENT IMPACT:")
    print(f"   • Total Clients: {integrated_report['client_impact']['total_clients']}")
    print(f"   • Impacted Clients: {integrated_report['client_impact']['impacted_clients']}")
    print(f"   • Total Recommendations: {integrated_report['client_impact']['total_recommendations']}")
    print(f"   • Potential MRR Increase: ${integrated_report['client_impact']['potential_mrr_increase']:,}\n")

    if integrated_report['client_impact']['high_priority_actions']:
        print("🚨 HIGH PRIORITY ACTIONS:")
        print("-" * 80)
        for action in integrated_report['client_impact']['high_priority_actions'][:5]:
            print(f"\n   • {action['client']}")
            print(f"     → {action['recommendation']}")
            print(f"     💰 {action['mrr_increase']}")

    print("\n" + "="*80 + "\n")
    print("✅ Integrated report saved to integrated_report.json\n")

    return integrated_report


def compliance_to_client_action_plan():
    """
    Map compliance changes to specific client actions
    """
    print("="*80)
    print("COMPLIANCE-TO-CLIENT ACTION PLAN")
    print("="*80 + "\n")

    # Get compliance changes
    updater = ComplianceUpdater()
    updater.run_update_cycle()

    # Get client data
    monitor = ClientMonitor()
    monitor.load_clients()

    # Map changes to affected clients
    action_plan = []

    for change in updater.changes:
        if change.type == "new" or change.type == "updated":
            # Find affected clients
            affected = [
                client for client in monitor.clients
                if client.industry == change.industry
            ]

            for client in affected:
                # Determine required action based on change
                if "liveness" in change.impact.lower():
                    if "Liveness" not in client.services:
                        action_plan.append({
                            "client": client.name,
                            "compliance_change": change.change,
                            "required_action": "Implement Liveness Detection",
                            "deadline": change.effective_date,
                            "priority": change.severity
                        })

                elif "face match" in change.impact.lower():
                    if "Face Match" not in client.services:
                        action_plan.append({
                            "client": client.name,
                            "compliance_change": change.change,
                            "required_action": "Implement Face Matching",
                            "deadline": change.effective_date,
                            "priority": change.severity
                        })

    # Print action plan
    if action_plan:
        print(f"📋 {len(action_plan)} actions required:\n")

        # Sort by priority
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        action_plan.sort(key=lambda x: priority_order.get(x['priority'], 99))

        for i, action in enumerate(action_plan, 1):
            print(f"{i}. [{action['priority'].upper()}] {action['client']}")
            print(f"   Compliance: {action['compliance_change']}")
            print(f"   Action: {action['required_action']}")
            print(f"   Deadline: {action['deadline']}\n")

    else:
        print("✅ All clients are compliant with latest regulations\n")

    # Save action plan
    with open('compliance_action_plan.json', 'w') as f:
        json.dump(action_plan, f, indent=2)

    print(f"✅ Action plan saved to compliance_action_plan.json\n")

    return action_plan


if __name__ == "__main__":
    print("\n🚀 Running Integrated Compliance & Client Monitoring System\n")

    # Run integrated analysis
    report = integrated_analysis()

    # Generate action plan
    print("\n" + "="*80 + "\n")
    action_plan = compliance_to_client_action_plan()

    print("="*80)
    print("✅ INTEGRATED SYSTEM COMPLETE")
    print("="*80)
    print("\nGenerated Files:")
    print("  • integrated_report.json - Full analysis report")
    print("  • compliance_action_plan.json - Client-specific actions")
    print("  • compliance_changes.json - Detailed compliance changes")
    print("  • client_monitoring_report.json - Client monitoring data")
    print()
