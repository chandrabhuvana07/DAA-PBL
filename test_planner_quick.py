#!/usr/bin/env python3
"""
Quick Test Script for Smart Signal Optimizer
Tests the Branch & Bound planner before running the full app
"""

import sys
import time

def test_planner():
    print("🧪 Testing Smart Signal Optimizer Planner...")
    print("=" * 45)

    try:
        # Import the planner from our integrated app
        sys.path.append('.')
        from smart_signal_app import BranchAndBoundPlanner

        # Test configuration
        config = {
            'phases': [
                {'id': 'NS', 'min_green': 5, 'max_green': 40, 'saturation_flow': 0.5},
                {'id': 'EW', 'min_green': 5, 'max_green': 40, 'saturation_flow': 0.5}
            ],
            'cycle_min': 30,
            'cycle_max': 90,
            'lost_time': 4,
            'granularity_seconds': 1
        }

        planner = BranchAndBoundPlanner(config)

        # Test scenarios
        test_cases = [
            {'name': 'Light Traffic', 'queues': {'NS': 5, 'EW': 3}},
            {'name': 'Heavy NS Traffic', 'queues': {'NS': 20, 'EW': 8}},
            {'name': 'Heavy EW Traffic', 'queues': {'NS': 6, 'EW': 18}},
            {'name': 'Balanced Traffic', 'queues': {'NS': 12, 'EW': 12}},
            {'name': 'No Traffic', 'queues': {'NS': 0, 'EW': 0}},
        ]

        print("Running test scenarios:")
        print("-" * 45)

        all_passed = True
        total_time = 0

        for i, case in enumerate(test_cases, 1):
            result = planner.plan(case['queues'])
            compute_time = result['stats']['compute_time_ms']
            total_time += compute_time

            # Check if result is valid
            is_valid = (
                result['stats']['feasible'] and
                compute_time < 200 and
                result['plan']['NS'] >= 5 and result['plan']['NS'] <= 40 and
                result['plan']['EW'] >= 5 and result['plan']['EW'] <= 40
            )

            status = "✅ PASS" if is_valid else "❌ FAIL"
            if not is_valid:
                all_passed = False

            print(f"{i}. {case['name']:<18} | NS:{result['plan']['NS']:2d}s EW:{result['plan']['EW']:2d}s | "
                  f"Cost:{result['cost']:5.1f} | Time:{compute_time:5.1f}ms | {status}")

        avg_time = total_time / len(test_cases)

        print("-" * 45)
        print(f"📊 Test Summary:")
        print(f"   • All tests passed: {'✅ YES' if all_passed else '❌ NO'}")
        print(f"   • Average compute time: {avg_time:.1f}ms (target: <200ms)")
        print(f"   • Performance target met: {'✅ YES' if avg_time < 200 else '❌ NO'}")

        if all_passed and avg_time < 200:
            print(f"\n🎉 All tests passed! The planner is working correctly.")
            print(f"   Ready to run the full application with: python smart_signal_app.py")
            return True
        else:
            print(f"\n⚠️  Some tests failed. Please check the implementation.")
            return False

    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("   Make sure smart_signal_app.py is in the current directory")
        return False
    except Exception as e:
        print(f"❌ Test error: {e}")
        return False

if __name__ == '__main__':
    success = test_planner()
    sys.exit(0 if success else 1)
