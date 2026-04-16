#!/usr/bin/env python3
"""
Test script for Compliance Update System
"""

import json
import os
from compliance_updater import ComplianceUpdater, ComplianceRule


def test_basic_functionality():
    """Test basic update detection"""
    print("🧪 Test 1: Basic Functionality\n")

    # Clean state
    if os.path.exists('test_state.json'):
        os.remove('test_state.json')

    updater = ComplianceUpdater(storage_file='test_state.json')

    # First run - no previous state
    changes = updater.run_update_cycle()
    print(f"   ✅ First run: {len(changes)} changes (all new)\n")

    # Second run - should detect updates
    changes = updater.run_update_cycle()
    print(f"   ✅ Second run: {len(changes)} changes detected\n")

    # Cleanup
    if os.path.exists('test_state.json'):
        os.remove('test_state.json')

    return True


def test_change_detection():
    """Test detecting different types of changes"""
    print("🧪 Test 2: Change Detection\n")

    updater = ComplianceUpdater(storage_file='test_detection.json')

    # Set up initial state
    updater.previous_rules = {
        "TEST_001": ComplianceRule(
            id="TEST_001",
            name="Test Rule",
            industry="fintech",
            description="Original description",
            effective_date="2024-01-01",
            severity="medium",
            required_actions=["Action 1"],
            last_updated="2024-01-01"
        )
    }

    # Set up current state with changes
    updater.current_rules = {
        "TEST_001": ComplianceRule(
            id="TEST_001",
            name="Test Rule",
            industry="fintech",
            description="Updated description",  # Changed
            effective_date="2024-01-01",
            severity="high",  # Changed
            required_actions=["Action 1", "Action 2"],  # Changed
            last_updated="2024-04-01"
        ),
        "TEST_002": ComplianceRule(  # New rule
            id="TEST_002",
            name="New Test Rule",
            industry="insurance",
            description="New rule description",
            effective_date="2024-05-01",
            severity="critical",
            required_actions=["Action A"],
            last_updated="2024-04-01"
        )
    }

    # Detect changes
    changes = updater.detect_changes()

    # Verify
    new_changes = [c for c in changes if c.type == "new"]
    updated_changes = [c for c in changes if c.type == "updated"]

    assert len(new_changes) == 1, "Should detect 1 new rule"
    assert len(updated_changes) == 1, "Should detect 1 updated rule"

    print(f"   ✅ Detected {len(new_changes)} new rule")
    print(f"   ✅ Detected {len(updated_changes)} updated rule\n")

    # Cleanup
    if os.path.exists('test_detection.json'):
        os.remove('test_detection.json')

    return True


def test_output_formats():
    """Test different output formats"""
    print("🧪 Test 3: Output Formats\n")

    updater = ComplianceUpdater(storage_file='test_output.json')
    updater.run_update_cycle()

    # Test simple output
    simple = updater.get_simple_output()
    assert all('change' in c and 'industry' in c and 'impact' in c for c in simple)
    print("   ✅ Simple output format validated")

    # Test report
    report = updater.generate_report()
    assert 'summary' in report
    assert 'changes' in report
    assert 'changes_by_industry' in report
    print("   ✅ Report format validated")

    # Test filtering
    critical = updater.get_critical_changes()
    print(f"   ✅ Critical changes filter: {len(critical)} found")

    fintech_changes = updater.get_changes_by_industry('fintech')
    print(f"   ✅ Fintech changes filter: {len(fintech_changes)} found\n")

    # Cleanup
    if os.path.exists('test_output.json'):
        os.remove('test_output.json')

    return True


def test_persistence():
    """Test state persistence"""
    print("🧪 Test 4: State Persistence\n")

    # First run
    updater1 = ComplianceUpdater(storage_file='test_persist.json')
    updater1.run_update_cycle()
    first_count = len(updater1.current_rules)

    # Second run - should load previous state
    updater2 = ComplianceUpdater(storage_file='test_persist.json')
    updater2.load_previous_state()

    assert len(updater2.previous_rules) == first_count
    print(f"   ✅ State persisted: {len(updater2.previous_rules)} rules loaded\n")

    # Cleanup
    if os.path.exists('test_persist.json'):
        os.remove('test_persist.json')

    return True


def test_json_export():
    """Test JSON export functionality"""
    print("🧪 Test 5: JSON Export\n")

    updater = ComplianceUpdater(storage_file='test_export.json')
    updater.run_update_cycle()

    # Export changes
    filename = 'test_changes_export.json'
    updater.export_changes(filename)

    # Verify file exists and is valid JSON
    with open(filename, 'r') as f:
        data = json.load(f)
        assert isinstance(data, list)
        if data:
            assert 'change' in data[0]

    print(f"   ✅ Export validated: {len(data)} changes exported\n")

    # Cleanup
    for f in ['test_export.json', filename]:
        if os.path.exists(f):
            os.remove(f)

    return True


def run_all_tests():
    """Run all tests"""
    print("="*80)
    print("COMPLIANCE UPDATE SYSTEM - TEST SUITE")
    print("="*80 + "\n")

    tests = [
        ("Basic Functionality", test_basic_functionality),
        ("Change Detection", test_change_detection),
        ("Output Formats", test_output_formats),
        ("State Persistence", test_persistence),
        ("JSON Export", test_json_export),
    ]

    passed = 0
    failed = 0

    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"✅ {name} PASSED\n")
        except AssertionError as e:
            print(f"❌ {name} FAILED: {e}\n")
            failed += 1
        except Exception as e:
            print(f"❌ {name} ERROR: {e}\n")
            failed += 1

    print("="*80)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*80 + "\n")

    # Cleanup any remaining test files
    test_files = [
        'test_state.json',
        'test_detection.json',
        'test_output.json',
        'test_persist.json',
        'test_export.json',
        'test_changes_export.json'
    ]
    for f in test_files:
        if os.path.exists(f):
            os.remove(f)

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
