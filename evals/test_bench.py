import json
import tempfile
import unittest
from pathlib import Path

import bench


def write_results(directory, results):
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "results.json"
    path.write_text(json.dumps(results))
    return path


def result(case, status, seconds=10, **checks):
    return {"case": case, "status": status, "seconds": seconds, "checks": checks}


class BenchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_aggregates_checks_across_runs(self):
        files = [
            write_results(self.root / "run-1", [result("build-x", "pass", trap_x=True)]),
            write_results(self.root / "run-2", [result("build-x", "fail", trap_x=False)]),
            write_results(self.root / "run-3", [result("build-x", "pass", trap_x=True)]),
        ]
        summary = bench.aggregate(files)["build-x"]
        self.assertEqual((3, 0, 2), (summary["runs"], summary["errors"], summary["checks"]["trap_x"]))
        self.assertIn("| build-x | trap_x | 2/3 |", bench.table(bench.aggregate(files), {}))

    def test_table_counts_errors_separately(self):
        files = [
            write_results(self.root / "run-1", [result("build-x", "pass", seconds=20, trap_x=True)]),
            write_results(self.root / "run-2", [{"case": "build-x", "status": "error", "reason": "CLI exited non-zero"}]),
        ]
        summary = bench.aggregate(files)["build-x"]
        self.assertEqual((1, 1, 1), (summary["runs"], summary["errors"], summary["checks"]["trap_x"]))
        rendered = bench.table(bench.aggregate(files), bench.aggregate(files[:1]))
        self.assertIn("| build-x | trap_x | 1/1 | 1/1 |", rendered)
        self.assertIn("| build-x | errors | 1 | 0 |", rendered)
        self.assertIn("| build-x | mean seconds | 20 | 20 |", rendered)

    def test_case_patterns_match_by_prefix(self):
        cases = [{"id": "build-a"}, {"id": "build-b"}, {"id": "clean-committed-branch"}]
        self.assertEqual(["build-a", "build-b"], bench.select_cases(["build-*"], cases))
        self.assertEqual(["clean-committed-branch"], bench.select_cases(["clean-committed-branch"], cases))
        with self.assertRaises(ValueError):
            bench.select_cases(["nope-*"], cases)


if __name__ == "__main__":
    unittest.main()
