#!/usr/bin/env python3
"""
Compliance Update System
Tracks regulatory changes and detects impacts on clients
"""

import json
from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import random


@dataclass
class ComplianceRule:
    """Compliance rule model"""
    id: str
    name: str
    industry: str
    description: str
    effective_date: str
    severity: str
    required_actions: List[str]
    last_updated: str


@dataclass
class ComplianceChange:
    """Detected change model"""
    change: str
    industry: str
    impact: str
    type: str  # 'new', 'updated', 'removed'
    severity: str
    effective_date: str
    previous_value: str = None


class ComplianceUpdater:
    """Main compliance update tracking system"""

    def __init__(self, storage_file='compliance_state.json'):
        self.storage_file = storage_file
        self.current_rules = {}
        self.previous_rules = {}
        self.changes = []

    def load_previous_state(self):
        """Load previous compliance state from storage"""
        try:
            with open(self.storage_file, 'r') as f:
                data = json.load(f)
                self.previous_rules = {
                    rule['id']: ComplianceRule(**rule)
                    for rule in data.get('rules', [])
                }
                print(f"✅ Loaded {len(self.previous_rules)} previous rules")
        except FileNotFoundError:
            print("ℹ️  No previous state found, starting fresh")
            self.previous_rules = {}
        except Exception as e:
            print(f"⚠️  Error loading state: {e}")
            self.previous_rules = {}

    def save_current_state(self):
        """Save current compliance state to storage"""
        data = {
            'last_updated': datetime.now().isoformat(),
            'rules': [asdict(rule) for rule in self.current_rules.values()]
        }
        with open(self.storage_file, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"✅ Saved {len(self.current_rules)} rules to state")

    def fetch_updates(self, mock=True):
        """
        Fetch compliance updates
        In production, this would call external APIs
        For now, simulate with mock data
        """
        if mock:
            return self._simulate_updates()
        else:
            # In production, implement API calls here
            # return self._fetch_from_rbi_api()
            # return self._fetch_from_sebi_api()
            pass

    def _simulate_updates(self) -> List[ComplianceRule]:
        """Simulate fetching compliance updates"""
        print("📡 Simulating compliance updates fetch...\n")

        # Base rules (existing)
        base_rules = [
            ComplianceRule(
                id="RBI_2024_KYC",
                name="RBI Enhanced KYC Guidelines 2024",
                industry="fintech",
                description="Enhanced KYC rules requiring stronger verification including liveness detection",
                effective_date="2024-06-01",
                severity="critical",
                required_actions=["Implement liveness detection", "Update KYC workflow"],
                last_updated="2024-03-15"
            ),
            ComplianceRule(
                id="IRDAI_2024_VERIFY",
                name="IRDAI Customer Verification Update",
                industry="insurance",
                description="Insurance companies must implement face matching for policy issuance",
                effective_date="2024-05-15",
                severity="high",
                required_actions=["Deploy face matching", "Train support staff"],
                last_updated="2024-02-20"
            ),
            ComplianceRule(
                id="SEBI_2024_DEMAT",
                name="SEBI Demat Account Opening Rules",
                industry="investment",
                description="Enhanced verification for demat account opening",
                effective_date="2024-07-01",
                severity="high",
                required_actions=["Multi-factor verification", "Video KYC"],
                last_updated="2024-03-01"
            ),
        ]

        # Simulate new updates (randomly add/modify rules)
        updates = base_rules.copy()

        # 50% chance to add new rule
        if random.random() > 0.5 or len(self.previous_rules) == 0:
            new_rules = [
                ComplianceRule(
                    id="RBI_2024_AML",
                    name="RBI AML Transaction Monitoring",
                    industry="fintech",
                    description="Mandatory AML screening for all transactions above ₹50,000",
                    effective_date="2024-08-01",
                    severity="critical",
                    required_actions=["Implement AML screening", "Real-time monitoring"],
                    last_updated=datetime.now().isoformat()
                ),
                ComplianceRule(
                    id="IRDAI_2024_FRAUD",
                    name="IRDAI Fraud Prevention Guidelines",
                    industry="insurance",
                    description="Enhanced fraud detection for claim processing",
                    effective_date="2024-09-01",
                    severity="high",
                    required_actions=["Deploy fraud detection AI", "Claim verification"],
                    last_updated=datetime.now().isoformat()
                ),
                ComplianceRule(
                    id="MCA_2024_DIRECTOR",
                    name="MCA Director KYC Requirements",
                    industry="fintech",
                    description="Mandatory director KYC for all financial service companies",
                    effective_date="2024-10-01",
                    severity="medium",
                    required_actions=["Collect director documents", "Verify board members"],
                    last_updated=datetime.now().isoformat()
                ),
            ]
            # Add 1-2 random new rules
            num_new = random.randint(1, 2)
            updates.extend(random.sample(new_rules, num_new))

        # 30% chance to update existing rule
        if random.random() > 0.7 and updates:
            rule_to_update = random.choice(updates[:3])  # Update one of the base rules
            rule_to_update.description += " - Updated requirements"
            rule_to_update.last_updated = datetime.now().isoformat()
            rule_to_update.severity = "critical"  # Escalate severity

        # 10% chance to remove a rule (simulate rule expiration)
        if random.random() > 0.9 and len(updates) > 3:
            updates.pop()

        return updates

    def detect_changes(self) -> List[ComplianceChange]:
        """
        Compare current rules with previous state
        Detect: new rules, updated rules, removed rules
        """
        changes = []

        # Convert to dict for easier lookup
        current_ids = set(self.current_rules.keys())
        previous_ids = set(self.previous_rules.keys())

        # Detect NEW rules
        new_ids = current_ids - previous_ids
        for rule_id in new_ids:
            rule = self.current_rules[rule_id]
            changes.append(ComplianceChange(
                change=f"New {rule.name}",
                industry=rule.industry,
                impact=rule.description,
                type="new",
                severity=rule.severity,
                effective_date=rule.effective_date
            ))

        # Detect REMOVED rules
        removed_ids = previous_ids - current_ids
        for rule_id in removed_ids:
            rule = self.previous_rules[rule_id]
            changes.append(ComplianceChange(
                change=f"Removed {rule.name}",
                industry=rule.industry,
                impact=f"Rule {rule.name} is no longer applicable",
                type="removed",
                severity="low",
                effective_date=datetime.now().strftime("%Y-%m-%d")
            ))

        # Detect UPDATED rules
        common_ids = current_ids & previous_ids
        for rule_id in common_ids:
            current = self.current_rules[rule_id]
            previous = self.previous_rules[rule_id]

            # Check if anything changed
            if (current.description != previous.description or
                current.severity != previous.severity or
                current.required_actions != previous.required_actions):

                # Determine what changed
                change_details = []
                if current.description != previous.description:
                    change_details.append("description updated")
                if current.severity != previous.severity:
                    change_details.append(f"severity changed to {current.severity}")
                if current.required_actions != previous.required_actions:
                    change_details.append("requirements updated")

                changes.append(ComplianceChange(
                    change=f"Updated {current.name}",
                    industry=current.industry,
                    impact=f"{current.description} ({', '.join(change_details)})",
                    type="updated",
                    severity=current.severity,
                    effective_date=current.effective_date,
                    previous_value=previous.description
                ))

        return changes

    def run_update_cycle(self):
        """
        Run a complete update cycle:
        1. Load previous state
        2. Fetch new updates
        3. Detect changes
        4. Save new state
        """
        print("="*80)
        print("COMPLIANCE UPDATE SYSTEM")
        print("="*80 + "\n")

        # Step 1: Load previous state
        print("📂 Loading previous compliance state...")
        self.load_previous_state()
        print()

        # Step 2: Fetch updates
        print("🔍 Fetching compliance updates...")
        new_rules = self.fetch_updates(mock=True)
        self.current_rules = {rule.id: rule for rule in new_rules}
        print(f"✅ Fetched {len(self.current_rules)} current rules\n")

        # Step 3: Detect changes
        print("🔎 Detecting changes...")
        self.changes = self.detect_changes()
        print(f"✅ Detected {len(self.changes)} changes\n")

        # Step 4: Save current state
        print("💾 Saving current state...")
        self.save_current_state()
        print()

        return self.changes

    def print_changes(self):
        """Print detected changes in readable format"""
        if not self.changes:
            print("✅ No changes detected - All compliance rules up to date\n")
            return

        print("="*80)
        print("COMPLIANCE CHANGES DETECTED")
        print("="*80 + "\n")

        # Group by type
        new_rules = [c for c in self.changes if c.type == "new"]
        updated_rules = [c for c in self.changes if c.type == "updated"]
        removed_rules = [c for c in self.changes if c.type == "removed"]

        # Print NEW rules
        if new_rules:
            print("🆕 NEW RULES")
            print("-" * 80)
            for change in new_rules:
                print(f"\n  📋 {change.change}")
                print(f"     Industry: {change.industry}")
                print(f"     Severity: {change.severity.upper()}")
                print(f"     Impact: {change.impact}")
                print(f"     Effective: {change.effective_date}")
            print()

        # Print UPDATED rules
        if updated_rules:
            print("🔄 UPDATED RULES")
            print("-" * 80)
            for change in updated_rules:
                print(f"\n  📝 {change.change}")
                print(f"     Industry: {change.industry}")
                print(f"     Severity: {change.severity.upper()}")
                print(f"     Impact: {change.impact}")
                if change.previous_value:
                    print(f"     Previous: {change.previous_value[:60]}...")
            print()

        # Print REMOVED rules
        if removed_rules:
            print("🗑️  REMOVED RULES")
            print("-" * 80)
            for change in removed_rules:
                print(f"\n  ❌ {change.change}")
                print(f"     Industry: {change.industry}")
                print(f"     Impact: {change.impact}")
            print()

        print("="*80 + "\n")

    def export_changes(self, filename='compliance_changes.json'):
        """Export changes to JSON file"""
        output = [asdict(change) for change in self.changes]

        with open(filename, 'w') as f:
            json.dump(output, f, indent=2)

        print(f"✅ Changes exported to {filename}\n")
        return filename

    def get_simple_output(self) -> List[Dict[str, str]]:
        """Get output in requested simple format"""
        return [
            {
                "change": change.change,
                "industry": change.industry,
                "impact": change.impact
            }
            for change in self.changes
        ]

    def get_changes_by_industry(self, industry: str) -> List[ComplianceChange]:
        """Filter changes by industry"""
        return [c for c in self.changes if c.industry == industry]

    def get_critical_changes(self) -> List[ComplianceChange]:
        """Get only critical severity changes"""
        return [c for c in self.changes if c.severity == "critical"]

    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive update report"""
        return {
            "generated_at": datetime.now().isoformat(),
            "summary": {
                "total_changes": len(self.changes),
                "new_rules": len([c for c in self.changes if c.type == "new"]),
                "updated_rules": len([c for c in self.changes if c.type == "updated"]),
                "removed_rules": len([c for c in self.changes if c.type == "removed"]),
                "critical_changes": len([c for c in self.changes if c.severity == "critical"]),
            },
            "changes": [asdict(c) for c in self.changes],
            "changes_by_industry": {
                industry: len([c for c in self.changes if c.industry == industry])
                for industry in set(c.industry for c in self.changes)
            }
        }


def main():
    """Main execution function"""
    print("🚀 Starting Compliance Update System...\n")

    # Initialize updater
    updater = ComplianceUpdater()

    # Run update cycle
    changes = updater.run_update_cycle()

    # Print changes
    updater.print_changes()

    # Export changes
    updater.export_changes()

    # Show simple output format
    if changes:
        print("📄 Simple Output Format:")
        print("-" * 80)
        simple = updater.get_simple_output()
        print(json.dumps(simple[:3], indent=2))  # Show first 3
        if len(simple) > 3:
            print(f"... and {len(simple) - 3} more changes")
        print()

    return updater.generate_report()


if __name__ == "__main__":
    report = main()
