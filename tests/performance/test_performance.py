import time
import pytest
from iot_framework.engine import ColdStorageEngine


@pytest.mark.performance
def test_rule_evaluation_response_time():
    engine = ColdStorageEngine()
    start = time.perf_counter()
    for second in range(10_000):
        engine.update_temperature(5.0, second)
        engine.tick(second)
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0, f"10,000 rule evaluations took {elapsed:.3f}s"


@pytest.mark.performance
def test_event_load_and_stress():
    engine = ColdStorageEngine()
    start = time.perf_counter()
    for second in range(5_000):
        engine.update_power(False, second)
        engine.update_power(True, second + 1)
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0
    assert len(engine.events) == 5_000


@pytest.mark.performance
def test_process_memory_is_below_reasonable_limit():
    import psutil
    process = psutil.Process()
    memory_mb = process.memory_info().rss / (1024 * 1024)
    assert memory_mb < 1024
