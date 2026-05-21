from typing import Dict
from dataclasses import dataclass
from Options import Toggle, PerGameCommonOptions

class ShuffleHistoriaCrux(Toggle):
    """Allow randomization of the Historia Crux (entrance rando)"""
    display_name = "Shuffle Historia Crux"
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

@dataclass
class FF132GameOptions(PerGameCommonOptions):
    shuffle_historia_crux: ShuffleHistoriaCrux
    allow_dlc_items: AllowDLCItems
    fully_remote_items: FullyRemoteItems