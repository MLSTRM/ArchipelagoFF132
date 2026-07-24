from typing import Dict
from dataclasses import dataclass
from Options import Toggle, PerGameCommonOptions, Choice, Range

class ShuffleHistoriaCrux(Toggle):
    """Allow randomization of the Historia Crux (entrance rando)"""
    display_name = "Shuffle Historia Crux"
    default = True

class AllowDLCLocations(Toggle):
    """Allow DLC locations to be in scope for Crux randomisation"""
    display_name = "Allow DLC Locations"
    default = False

class AllowDLCItems(Toggle):
    """Allow DLC items in the pool (requires additional DLC Restoration mod)"""
    display_name = "Allow DLC Items"
    default = False

class FullyRemoteItems(Toggle):
    """
    Have Archipelago handle excluded locations instead of filling them locally.
    """
    display_name = "Fully Remote Items"
    default = True

class FixedHistoriaCruxStart(Choice):
    """
    When using Shuffle Historia Crux, whether or not the starting location(s) should
    be fixed to be:
    - 0: None
    - 1: Bodhum 3AF
    - 2: Bodhum 3AF -> Bresha 5AF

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

class WinConditionType(Choice):
    """
    In addition to reaching the end of Academia 500AF, extra conditions can be placed
    which will prevent you from accessing the final bosses until they are completed.
    - 0: No additional checks
    - 1: Fragment Hunt - A minimum number of fragments will be required
    """
    display_name = "Win Condition"
    option_none = 0x0
    option_fragment_count = 0x1
    default = option_none

class WinConditionFragmentHuntCount(Range):
    """
    If the win condition is set to "Fragment Count" this controls how many fragments are required

    NOTE: Currently game logic does not take this into account at all, so UT may falsely report
    "Go Mode" when you do not have enough fragments. Until more (or at least most) of them are in
    the pool this will likely not be resolved. Sorry :)
    """
    display_name = "Fragment Hunt Count"
    range_start = 0
    range_end = 160
    default = 0

class WinConditionRequireFinalBosses(Toggle):
    """
    If disabled, victory will be granted once whatever win condition check is cleared at the end of
    Academia 500AF.
    If enabled, the final bosses must be defeated to win the seed.
    """
    display_name = "Require Final Bosses for victory"
    default = True

@dataclass
class FF132GameOptions(PerGameCommonOptions):
    shuffle_historia_crux: ShuffleHistoriaCrux
    allow_dlc_items: AllowDLCItems
    fully_remote_items: FullyRemoteItems
    allow_dlc_locations: AllowDLCLocations
    fixed_crux_start: FixedHistoriaCruxStart
    win_condition: WinConditionType
    win_condition_fragment_hunt: WinConditionFragmentHuntCount
    win_condition_require_final: WinConditionRequireFinalBosses