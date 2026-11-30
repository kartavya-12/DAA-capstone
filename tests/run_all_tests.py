"""
Master Unit Test Runner for Mini-Courier Planner
Executes all algorithm test suites and reports detailed pass/fail status.
"""

import unittest
import sys
import os

# Add root directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tests.test_sorting import TestMergeSort
from tests.test_knapsack import TestKnapsackDP
from tests.test_dijkstra import TestDijkstra
from tests.test_tsp import TestNearestNeighborTSP


def run_all_suites():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestMergeSort))
    suite.addTests(loader.loadTestsFromTestCase(TestKnapsackDP))
    suite.addTests(loader.loadTestsFromTestCase(TestDijkstra))
    suite.addTests(loader.loadTestsFromTestCase(TestNearestNeighborTSP))

    print("=" * 70)
    print("MINI-COURIER PLANNER: COMPREHENSIVE ALGORITHM TEST RUNNER")
    print("Academic Assignment - K.R. Mangalam University")
    print("=" * 70)

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("\n" + "=" * 70)
    print("TEST EXECUTION SUMMARY:")
    print(f"Total Tests Run: {result.testsRun}")
    print(f"Passed:          {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures:        {len(result.failures)}")
    print(f"Errors:          {len(result.errors)}")
    print("=" * 70)

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_all_suites()
    sys.exit(0 if success else 1)
