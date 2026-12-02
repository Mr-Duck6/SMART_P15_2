import pytest
from iot_framework.engine import Severity


@pytest.mark.unit
def test_door_warning_after_two_minutes(engine):
    engine.update_door(True, 0)
    assert engine.tick(120) == []
    events = engine.tick(121)
    assert events[0].severity == Severity.WARNING


@pytest.mark.unit
def test_door_alarm_after_five_minutes(engine):
    engine.update_door(True, 0)
    engine.tick(121)
    events = engine.tick(301)
    assert any(e.severity == Severity.ALARM for e in events)


@pytest.mark.unit
def test_closing_door_resets_open_timer(engine):
    engine.update_door(True, 0)
    engine.update_door(False, 100)
    assert engine.tick(400) == []


@pytest.mark.unit
def test_power_loss_message_and_duration(engine):
    engine.update_power(False, 10)
    assert engine.events[-1].message == "Не відчиняти камери"
    assert engine.power_loss_duration(70) == 60
    engine.update_power(True, 80)
    assert engine.power_loss_duration(100) == 0


@pytest.mark.unit
def test_mock_items_are_available(mock_items):
    assert mock_items["Chamber1_Temperature"] == 5.0
    assert mock_items["Chamber1_Door"] == "CLOSED"
