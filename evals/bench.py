import argparse
import contextlib
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import run

RUNNER = Path(__file__).with_name("run.py")


def select_cases(patterns, cases):
    selected = []
    for pattern in patterns:
        prefix = pattern[:-1] if pattern.endswith("*") else None
        matches = [c["id"] for c in cases if (c["id"].startswith(prefix) if prefix is not None else c["id"] == pattern)]
        if not matches:
            raise ValueError(f"no case matches {pattern!r}")
        selected += [m for m in matches if m not in selected]
    return selected


def aggregate(result_files):
    summaries = {}
    for path in result_files:
        for result in json.loads(Path(path).read_text()):
            summary = summaries.setdefault(result["case"], {"runs": 0, "errors": 0, "seconds": [], "checks": {}})
            if result["status"] == "error":
                summary["errors"] += 1
                continue
            summary["runs"] += 1
            summary["seconds"].append(result.get("seconds", 0))
            for name, passed in result.get("checks", {}).items():
                summary["checks"][name] = summary["checks"].get(name, 0) + bool(passed)
    return summaries


def cell(summary, row):
    if summary is None:
        return "–"
    if row == "errors":
        return str(summary["errors"])
    if row == "mean seconds":
        return str(round(sum(summary["seconds"]) / len(summary["seconds"]))) if summary["seconds"] else "–"
    return f'{summary["checks"].get(row, 0)}/{summary["runs"]}'


def table(base, head):
    lines = ["| Case | Check | Base | Head |", "|---|---|---|---|"]
    for case in sorted(base.keys() | head.keys()):
        checks = sorted(set(base.get(case, {}).get("checks", {})) | set(head.get(case, {}).get("checks", {})))
        for row in checks + ["errors", "mean seconds"]:
            lines.append(f"| {case} | {row} | {cell(base.get(case), row)} | {cell(head.get(case), row)} |")
    return "\n".join(lines)


@contextlib.contextmanager
def worktree(ref):
    with tempfile.TemporaryDirectory(prefix="bench-source-") as directory:
        source = Path(directory) / "source"
        subprocess.run(["git", "-C", str(run.ROOT), "worktree", "add", "-q", "--detach", str(source), ref], check=True)
        try:
            yield source
        finally:
            subprocess.run(["git", "-C", str(run.ROOT), "worktree", "remove", "--force", str(source)], check=False)


def run_arm(source, case_ids, output, args):
    def one(index):
        directory = output / f"run-{index}"
        command = [sys.executable, "-B", str(RUNNER), "run", "--source-root", str(source), "--output", str(directory),
                   "--model", args.model, "--effort", args.effort, "--timeout", str(args.timeout)]
        command += [part for case_id in case_ids for part in ("--case", case_id)]
        subprocess.run(command, check=False)
        return directory / "results.json"

    with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        files = list(pool.map(one, range(1, args.runs + 1)))
    return [path for path in files if path.exists()]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run build cases against two plugin versions and compare check pass rates.")
    parser.add_argument("--base")
    parser.add_argument("--head")
    parser.add_argument("--arm", choices=["base", "head", "both"], default="both")
    parser.add_argument("--case", action="append")
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort", default="medium")
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--concurrency", type=int, default=3)
    args = parser.parse_args(argv)
    arms = {arm: getattr(args, arm) for arm in ("base", "head") if args.arm in (arm, "both")}
    missing = [arm for arm, ref in arms.items() if not ref]
    if missing:
        parser.error("missing --" + " --".join(missing))
    case_ids = select_cases(args.case or ["build-*"], run.CASES)
    output = Path(tempfile.mkdtemp(prefix="bench-"))
    print(f"Results: {output}", flush=True)
    summaries = {}
    for arm, ref in arms.items():
        with worktree(ref) as source:
            summaries[arm] = aggregate(run_arm(source, case_ids, output / arm, args))
    report = table(summaries.get("base", {}), summaries.get("head", {}))
    (output / "table.md").write_text(report + "\n")
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
