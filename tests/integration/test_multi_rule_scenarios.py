import pytest
from iot_framework.engine import Severity


@pytest.mark.integration
def test_temperature_door_and_power_events_coexist(engine):
    engine.update_temperature(10.0, 0)
    engine.update_door(True, 0)
    engine.update_power(False, 0)
    engine.tick(301)
    kinds = {event.kind for event in engine.events}
    assert "power_loss" in kinds
    assert "temperature" in kinds
    assert "door" in kinds or "door_warning" in kinds


@pytest.mark.integration
def test_violation_log_contains_temperature_breach(engine):
    engine.update_temperature(1.0, 0)
    engine.tick(301)
    assert len(engine.violations) == 1
    assert engine.violations[0].kind == "temperature"


@pytest.mark.integration
def test_recovery_after_power_restore(engine):
    engine.update_power(False, 10)
    engine.update_power(True, 90)
    assert engine.state.power_available is True
    assert engine.power_loss_duration(120) == 0
