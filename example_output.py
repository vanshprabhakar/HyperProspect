#!/usr/bin/env python3
"""
Example: Generate output in the exact format requested
"""

from client_monitor import ClientMonitor
import json


def generate_simple_output():
    """Generate output in requested format"""

    monitor = ClientMonitor()
    monitor.load_clients()
    monitor.load_compliance_rules()

    # Generate recommendations
    recommendations = monitor.generate_upsell_recommendations()

    # Format as requested
    output = []
    for rec in recommendations:
        output.append({
            "client": rec.client,
            "impact": rec.impact,
            "recommendation": rec.recommendation,
            "estimated_mrr_increase": rec.estimated_mrr_increase
        })

    return output


if __name__ == "__main__":
    print("Generating output in requested format...\n")

    output = generate_simple_output()

    # Pretty print JSON
    print(json.dumps(output, indent=2))

    # Also save to file
    with open('simple_recommendations.json', 'w') as f:
        json.dump(output, f, indent=2)

    print(f"\n✅ Output saved to simple_recommendations.json")
    print(f"✅ Generated {len(output)} recommendations")
