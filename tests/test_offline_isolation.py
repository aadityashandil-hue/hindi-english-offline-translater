"""
test_offline_isolation.py - Network isolation and socket inspection tests.

Demonstrates that offline model loading and translation make exactly ZERO outbound network calls.
"""

import socket
import pytest
from src.model_manager import ModelManager, DIRECTION_HI_TO_EN, DIRECTION_EN_TO_HI
from src.translator import OfflineTranslator


class NetworkCallAttemptedError(RuntimeError):
    """Raised if any network connection is attempted during offline testing."""
    pass


def test_zero_network_traffic_during_translation(monkeypatch):
    """
    Measure and demonstrate that no outbound network connections are attempted
    during model loading and translation inference.
    
    We monkeypatch socket.socket.connect and socket.create_connection to record
    and reject any external network attempts.
    """
    attempted_connections = []

    original_connect = socket.socket.connect

    def guarded_connect(self, address):
        attempted_connections.append(address)
        raise NetworkCallAttemptedError(f"Outbound network connection forbidden: {address}")

    def guarded_create_connection(address, *args, **kwargs):
        attempted_connections.append(address)
        raise NetworkCallAttemptedError(f"Outbound network connection forbidden: {address}")

    # Patch socket-level networking
    monkeypatch.setattr(socket.socket, "connect", guarded_connect)
    monkeypatch.setattr(socket, "create_connection", guarded_create_connection)

    # Initialize a clean model manager and translator
    manager = ModelManager()
    translator = OfflineTranslator(model_manager=manager)

    # 1. Test Hindi -> English under network block
    res_hi = translator.translate_hi_to_en("नमस्ते, आप कैसे हैं?")
    assert res_hi.translated_text == "Hello, how are you?"
    assert res_hi.latency_seconds > 0

    # 2. Test English -> Hindi under network block
    res_en = translator.translate_en_to_hi("Hello, how are you?")
    assert len(res_en.translated_text) > 0
    assert res_en.latency_seconds > 0

    # Verify zero network connections were attempted
    assert len(attempted_connections) == 0, (
        f"Expected 0 network connection attempts, but recorded: {attempted_connections}"
    )

