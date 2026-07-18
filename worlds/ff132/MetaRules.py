from __future__ import annotations
from typing import Any
from rule_builder.rules import Rule, True_
from .Rules import HasTraitIncludingFixedRule

def build_win_condition_rule(world) -> Rule[Any]:
    win_type = world.options.win_condition.value
    if win_type == 0:
        return True_()
    if win_type == 1:
        return HasTraitIncludingFixedRule("Fragment", world.options.win_condition_fragment_hunt.value)
    return True_()