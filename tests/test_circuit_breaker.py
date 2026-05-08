import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from circuit_breaker import CircuitBreaker, CBState

def always_fail():
    raise Exception("failure")

def always_success():
    return "success"


def test_closed_to_open():
    cb = CircuitBreaker(failure_threshold=2)

    # 1er échec
    with pytest.raises(Exception):
        cb.call(always_fail)

    # 2e échec → doit ouvrir le circuit
    with pytest.raises(Exception):
        cb.call(always_fail)

    assert cb.state == CBState.OPEN