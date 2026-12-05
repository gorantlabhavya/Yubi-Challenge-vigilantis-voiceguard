
import json
import statistics
import time

from pathlib import Path

from src.audit_service import AuditService
from src.schemas import AuditRequest


BASE_DIR = Path(__file__).resolve().parents[1]

SAMPLE_FILE = BASE_DIR / "data" / "sample_transcripts.json"


def percentile(values, percentage):

    ordered = sorted(values)

    index = round(
        (percentage / 100) * (len(ordered) - 1)
    )

    return ordered[index]


def run_benchmark(iterations=1000):

    with SAMPLE_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:
        samples = json.load(file)

    service = AuditService()

    requests = [
        AuditRequest.model_validate(sample)
        for sample in samples
    ]

    durations = []

    total_calls = 0

    start_all = time.perf_counter()

    for index in range(iterations):

        request = requests[index % len(requests)]

        start = time.perf_counter()

        service.audit(request)

        elapsed = time.perf_counter() - start

        durations.append(elapsed * 1000)

        total_calls += 1

    total_time = time.perf_counter() - start_all

    throughput = total_calls / total_time

    print("\n======= VIGILANTIS BENCHMARK =======")

    print(f"Iterations: {total_calls}")

    print(f"Total time: {total_time:.4f} seconds")

    print(
        f"Average latency: "
        f"{statistics.mean(durations):.4f} ms"
    )

    print(
        f"P50 latency: "
        f"{percentile(durations, 50):.4f} ms"
    )

    print(
        f"P95 latency: "
        f"{percentile(durations, 95):.4f} ms"
    )

    print(
        f"P99 latency: "
        f"{percentile(durations, 99):.4f} ms"
    )

    print(
        f"Throughput: {throughput:.2f} audits/second"
    )

    print("===================================")


if __name__ == "__main__":
    run_benchmark()
