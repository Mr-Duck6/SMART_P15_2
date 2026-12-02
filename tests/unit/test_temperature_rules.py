import pytest
from iot_framework.engine import Severity


@pytest.mark.unit
def test_temperature_inside_range_does_not_alarm(engine):
    engine.update_temperature(5.0, 0)
    assert engine.tick(600) == []
    assert engine.violations == []


@pytest.mark.unit
@pytest.mark.parametrize("value", [1.9, 8.1, -20.0, 50.0])
def test_temperature_outside_range_alarms_after_five_minutes(engine, value):
    engine.update_temperature(value, 0)
    assert engine.tick(300) == []
    new_events = engine.tick(301)
    assert len(new_events) == 1
    assert new_events[0].severity == Severity.ALARM
    assert len(engine.violations) == 1


@pytest.mark.unit
def test_temperature_recovery_resets_timer(engine):
    engine.update_temperature(9.0, 0)
    engine.update_temperature(7.0, 200)
    assert engine.tick(600) == []


@pytest.mark.unit
def test_temperature_boundary_values_are_valid(engine):
    for value in (2.0, 8.0):
        engine.update_temperature(value, 0)
        assert engine.tick(1000) == []
