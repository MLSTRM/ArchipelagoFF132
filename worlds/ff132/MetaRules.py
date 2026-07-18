from __future__ import annotations
import dataclasses
from typing import Any
from BaseClasses import CollectionState
from rule_builder.rules import Rule, True_
from .Items import item_data_table
from .Rules import location_trait_data_table

@dataclasses.dataclass()
class HasTraitIncludingFixedRule(Rule[Any], game="Final Fantasy XIII-2"):
    trait: str
    count: int = 1

    def _instantiate(self, world):
        item_names = tuple(sorted(name for name, data in item_data_table.items() if self.trait in data.traits))
        location_names = tuple(sorted(name for name, traits in location_trait_data_table.items() if self.trait in traits))
        return self.Resolved(
            self.trait,
            item_names,
            location_names,
            count=self.count,
            player=world.player,
            caching_enabled=getattr(world, "rule_caching_enabled", False),
        )
    
    class Resolved(Rule.Resolved):
        trait: str
        item_names: tuple[str, ...]
        location_names: tuple[str, ...]
        count: int = 1

        def _evaluate(self, state: CollectionState) -> bool:
            found = state.count_from_list(self.item_names, self.player)
            for location in state.locations_checked:
                if location.player == self.player and location.name in self.location_names:
                    found += 1
                    if found >= self.count:
                        return True
            return False
        
        def item_dependencies(self) -> dict[str, set[int]]:
            return {item_name: {id(self)} for item_name in self.item_names}
        
        def location_dependencies(self) -> dict[str, set[int]]:
            return {location_name: {id(self)} for location_name in self.location_names}

def build_win_condition_rule(world) -> Rule[Any]:
    win_type = world.options.win_condition.value
    if win_type == 0:
        return True_()
    if win_type == 1:
        return HasTraitIncludingFixedRule("Fragment", world.options.win_condition_fragment_hunt.value)
    return True_()