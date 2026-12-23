"""Tests for socketio.kombu_manager stub types."""

from __future__ import annotations

import inspect
from typing import assert_type

from kombu.connection import Connection

import socketio.kombu_manager as mod
import socketio.pubsub_manager as pubsub_mod


class TestKombuManager:
    """Test KombuManager class type hints."""

    def test_exists(self) -> None:
        assert hasattr(mod, "KombuManager")
        assert inspect.isclass(mod.KombuManager)

    def test_inherits_pubsub_manager(self) -> None:
        assert issubclass(mod.KombuManager, pubsub_mod.PubSubManager)

    def test_init_signature(self) -> None:
        sig = inspect.signature(mod.KombuManager.__init__)
        params = list(sig.parameters.keys())
        assert params == [
            "self",
            "url",
            "channel",
            "write_only",
            "logger",
            "json",
            "connection_options",
            "exchange_options",
            "queue_options",
            "producer_options",
        ]

    def test_name_attribute(self) -> None:
        assert hasattr(mod.KombuManager, "name")

    def test_publisher_connection_attribute(self) -> None:
        manager = mod.KombuManager(url="memory://")
        assert hasattr(manager, "publisher_connection")
        assert_type(manager.publisher_connection, Connection)
        assert isinstance(manager.publisher_connection, Connection)

    def test_url_in_init(self) -> None:
        sig = inspect.signature(mod.KombuManager.__init__)
        params = list(sig.parameters.keys())
        assert "url" in params

    def test_connection_options_in_init(self) -> None:
        sig = inspect.signature(mod.KombuManager.__init__)
        params = list(sig.parameters.keys())
        assert "connection_options" in params

    def test_exchange_options_in_init(self) -> None:
        sig = inspect.signature(mod.KombuManager.__init__)
        params = list(sig.parameters.keys())
        assert "exchange_options" in params

    def test_queue_options_in_init(self) -> None:
        sig = inspect.signature(mod.KombuManager.__init__)
        params = list(sig.parameters.keys())
        assert "queue_options" in params

    def test_producer_options_in_init(self) -> None:
        sig = inspect.signature(mod.KombuManager.__init__)
        params = list(sig.parameters.keys())
        assert "producer_options" in params

    def test_initialize_method(self) -> None:
        assert hasattr(mod.KombuManager, "initialize")
        assert callable(mod.KombuManager.initialize)
