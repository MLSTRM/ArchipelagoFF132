from typing import Dict
from dataclasses import dataclass
from Options import Toggle, PerGameCommonOptions, Choice

class ShuffleHistoriaCrux(Toggle):
    """Allow randomization of the Historia Crux (entrance rando)"""
    display_name = "Shuffle Historia Crux"
    default = True

class AllowDLCLocations(Toggle):
    """Allow DLC locations to be in scope for Crux randomisation"""
    display_name = "Allow DLC Locations"
    default = True

class AllowDLCItems(Toggle):
    """Allow DLC items in the pool (requires additional DLC Restoration mod)"""
    display_name = "Allow DLC Items"
    default = True

class FullyRemoteItems(Toggle):
    """
    Have Archipelago handle excluded locations instead of filling them locally.

    Initial equipment always stays local.
    """
    display_name = "Fully Remote Items"
    default = True

class FixedHistoriaCruxStart(Choice):
    """
    When using Shuffle Historia Crux, whether or not the starting location(s) should
    be fixed to be:
    - None
    - Bodhum 3AF
    - Bodhum 3AF -> Bresha 5AF

    Note that when Allow DLC Locations is also enabled, the 3 DLC locations will be
    randomised and connected to the initial location even if it is fixed here.
    This option is recommended if not using enemy/boss randomisation at the point of
    converting the AP generated seed data into the rando modpack.
    """
    display_name = "Crux fixed start"
    option_none = 0x0
    option_bodhum = 0x1
    option_bodhum_bresha = 0x2
    default = option_none

@dataclass
class FF132GameOptions(PerGameCommonOptions):
    shuffle_historia_crux: ShuffleHistoriaCrux
    allow_dlc_items: AllowDLCItems
    fully_remote_items: FullyRemoteItems
    allow_dlc_locations: AllowDLCLocations
    fixed_crux_start: FixedHistoriaCruxStart