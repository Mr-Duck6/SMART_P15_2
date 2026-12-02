import pytest
from iot_framework.engine import ColdStorageEngine
from iot_framework.simulator import DeviceSimulator, SimEvent


@pytest.mark.simulation
def test_simulated_temperature_failure_creates_violation():
    engine = ColdStorageEngine()
    sim = DeviceSimulator(engine)
    sim.run([SimEvent(5, "temperature", 9.5)], until=306)
    assert any(event.kind == "temperature" for event in engine.violations)


@pytest.mark.simulation
def test_simulated_door_open_and_close():
    engine = ColdStorageEngine()
    sim = DeviceSimulator(engine)
    sim.run([
        SimEvent(0, "door", True),
        SimEvent(100, "door", False),
    ], until=400)
    assert not any(event.kind in ("door_warning", "door") for event in engine.events)


@pytest.mark.simulation
def test_simulated_power_outage_duration():
    engine = ColdStorageEngine()
    DeviceSimulator(engine).run([SimEvent(10, "power", False)], until=70)
    assert engine.power_loss_duration(70) == 60


@pytest.mark.simulation
def test_unknown_simulation_action_fails_fast():
    with pytest.raises(ValueError):
        DeviceSimulator(ColdStorageEngine()).run(
            [SimEvent(0, "unknown", None)], until=1
        )
