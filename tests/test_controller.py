#!/usr/bin/env pytest -vs
"""Tests for the Controller's MQTT startup ordering.

paho's network thread may connect and invoke callbacks the instant
loop_start() is called, and it dies with ValueError("Invalid host.") if
it wakes before connect_async() has recorded a host. The fake client
below makes both races deterministic: connect_async() records the host,
and loop_start() acts as a zero-latency network thread — it raises the
same ValueError when no host is set, and otherwise delivers CONNACK and
a retained ``homeassistant/status: online`` birth message synchronously.
If the controller starts the loop before the attributes its callbacks
use exist, construction raises AttributeError ('Controller' object has
no attribute 'executor'); if it starts the loop before connect_async(),
construction raises the ValueError.
"""

# Standard Python Libraries
from types import SimpleNamespace
from unittest.mock import MagicMock

# Geekpad Libraries
from weewx_ha import controller as controller_module

CONFIG_DICT = {
    "HomeAssistant": {
        "mqtt": {
            "hostname": "broker.test",
            "password": "test-fixture-not-a-secret",  # nosec
            "use_tls": False,
            "username": "weewx",
        },
        "node_id": "test_station",
        "station": {
            "name": "Test Station",
            "model": "T-1000",
            "manufacturer": "ACME",
        },
    }
}


class InstantBrokerClient:
    """mqtt.Client stand-in for a zero-latency broker.

    loop_start() plays the network thread at the worst timing paho
    permits: it fails like paho when no host has been recorded, and
    otherwise runs the CONNACK callback and then delivers the retained
    Home Assistant birth message that the on_connect subscription just
    matched — synchronously.
    """

    def __init__(self, *args, **kwargs):
        """Accept the mqtt.Client constructor signature."""
        self.host = None
        self.logger = None
        self.on_connect = None
        self.on_connect_fail = None
        self.on_disconnect = None
        self.on_message = None
        self.on_subscribe = None
        self.on_unsubscribe = None
        self.published: list[tuple[str, object]] = []
        self.subscribed: list[str] = []

    def connect_async(self, host, port=1883, keepalive=60):
        """Record the host for the network thread to use."""
        self.host = host

    def loop_start(self):
        """Connect instantly, as paho's network thread legally may."""
        if not self.host:
            raise ValueError("Invalid host.")
        self.on_connect(self, None, {}, 0, None)
        message = SimpleNamespace(topic="homeassistant/status", payload=b"online")
        self.on_message(self, None, message)

    def will_set(self, topic, payload=None, qos=0, retain=False):
        """Accept the last will."""

    def username_pw_set(self, username, password=None):
        """Accept credentials."""

    def tls_set_context(self, context=None):
        """Accept a TLS context."""

    def publish(self, topic, payload=None, qos=0, retain=False):
        """Record a publish."""
        self.published.append((topic, payload))

    def subscribe(self, topic, qos=0):
        """Record a subscription."""
        self.subscribed.append(topic)

    def connect(self, host, port=1883, keepalive=60):
        """Fail: the controller must set the host via connect_async()."""
        raise AssertionError("use connect_async() before loop_start()")


def test_mqtt_callbacks_cannot_outrun_initialization(monkeypatch):
    """A zero-latency broker must never observe a half-built controller."""
    monkeypatch.setattr(controller_module.mqtt, "Client", InstantBrokerClient)
    publish_discovery = MagicMock()
    monkeypatch.setattr(
        controller_module.ConfigPublisher, "publish_discovery", publish_discovery
    )

    controller = controller_module.Controller(MagicMock(), dict(CONFIG_DICT))

    # The connect handshake ran: availability published, birth topic subscribed.
    assert (controller.availability_topic, "online") in controller.mqtt_client.published
    assert "homeassistant/status" in controller.mqtt_client.subscribed
    # The birth message dispatched a discovery publish through the executor.
    controller.executor.shutdown(wait=True)
    publish_discovery.assert_called_once()
