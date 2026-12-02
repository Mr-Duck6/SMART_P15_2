from dataclasses import dataclass, field
from enum import Enum
from typing import List


class Severity(str, Enum):
    NORMAL = "normal"
    WARNING = "warning"
    ALARM = "alarm"


@dataclass
class DeviceState:
    temperature: float = 5.0
    door_open: bool = False
    power_available: bool = True
    compressor_on: bool = True


@dataclass
class Event:
    timestamp_seconds: int
    kind: str
    message: str
    severity: Severity


@dataclass
class ColdStorageEngine:
    min_temperature: float = 2.0
    max_temperature: float = 8.0
    temperature_grace_seconds: int = 300
    door_warning_seconds: int = 120
    door_alarm_seconds: int = 300
    state: DeviceState = field(default_factory=DeviceState)
    events: List[Event] = field(default_factory=list)
    violations: List[Event] = field(default_factory=list)
    _temperature_out_since: int | None = None
    _door_open_since: int | None = None
    _power_lost_since: int | None = None

    def update_temperature(self, value: float, now: int) -> None:
        self.state.temperature = value
        if value < self.min_temperature or value > self.max_temperature:
            if self._temperature_out_since is None:
                self._temperature_out_since = now
        else:
            self._temperature_out_since = None

    def update_door(self, is_open: bool, now: int) -> None:
        self.state.door_open = is_open
        if is_open and self._door_open_since is None:
            self._door_open_since = now
        elif not is_open:
            self._door_open_since = None

    def update_power(self, available: bool, now: int) -> None:
        self.state.power_available = available
        if not available and self._power_lost_since is None:
            self._power_lost_since = now
            self._emit(now, "power_loss", "Не відчиняти камери", Severity.ALARM)
        elif available:
            self._power_lost_since = None

    def tick(self, now: int) -> List[Event]:
        before = len(self.events)
        if self._temperature_out_since is not None:
            if now - self._temperature_out_since > self.temperature_grace_seconds:
                self._record_violation(now, "temperature",
                    f"Temperature {self.state.temperature}°C outside 2..8°C")
                self._temperature_out_since = None

        if self._door_open_since is not None:
            elapsed = now - self._door_open_since
            if elapsed > self.door_alarm_seconds:
                self._emit(now, "door", "Door open more than 5 minutes", Severity.ALARM)
                self._door_open_since = None
            elif elapsed > self.door_warning_seconds:
                if not any(e.kind == "door_warning" for e in self.events):
                    self._emit(now, "door_warning", "Door open more than 2 minutes", Severity.WARNING)

        return self.events[before:]

    def power_loss_duration(self, now: int) -> int:
        if self._power_lost_since is None:
            return 0
        return max(0, now - self._power_lost_since)

    def _record_violation(self, now: int, kind: str, message: str) -> None:
        event = Event(now, kind, message, Severity.ALARM)
        self.events.append(event)
        self.violations.append(event)

    def _emit(self, now: int, kind: str, message: str, severity: Severity) -> None:
        self.events.append(Event(now, kind, message, severity))
