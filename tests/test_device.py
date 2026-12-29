"""Tests for the shared device."""

from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.meest.const import DOMAIN
from custom_components.meest.device import build_device_info


def test_tracking_hub_is_named_plainly():
    entry = MockConfigEntry(domain=DOMAIN, data={"source": "tracking"})
    assert build_device_info(entry)["name"] == "Meest"


def test_account_name_leaves_out_the_phone_number():
    entry = MockConfigEntry(
        domain=DOMAIN, data={"source": "account", "login": "+380000000000"}
    )
    assert build_device_info(entry)["name"] == "Meest account"
    assert build_device_info(entry)["identifiers"] == {(DOMAIN, entry.entry_id)}
