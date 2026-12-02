from dataclasses import dataclass
from .engine import ColdStorageEngine


@dataclass(frozen=True)
class SimEvent:
    at: int
    action: str
    value: object


class DeviceSimulator:
    def __init__(self, engine: ColdStorageEngine):
        self.engine = engine

    def run(self, events: list[SimEvent], until: int) -> ColdStorageEngine:
        timeline = sorted(events, key=lambda item: item.at)
        index = 0
        for second in range(until + 1):
            while index < len(timeline) and timeline[index].at == second:
                item = timeline[index]
                if item.action == "temperature":
                    self.engine.update_temperature(float(item.value), second)
                elif item.action == "door":
                    self.engine.update_door(bool(item.value), second)
                elif item.action == "power":
                    self.engine.update_power(bool(item.value), second)
                else:
                    raise ValueError(f"Unknown simulation action: {item.action}")
                index += 1
            self.engine.tick(second)
        return self.engine
