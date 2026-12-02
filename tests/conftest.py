import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))

import pytest
from iot_framework.engine import ColdStorageEngine, DeviceState


@pytest.fixture
def engine():
    return ColdStorageEngine()


@pytest.fixture
def mock_items():
    return {
        "Chamber1_Temperature": 5.0,
        "Chamber1_Door": "CLOSED",
        "Power_Available": "ON",
        "Compressor1": "ON",
    }
