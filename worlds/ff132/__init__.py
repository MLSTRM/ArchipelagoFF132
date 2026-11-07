import json
import os
from typing import List, Any, Dict, Optional, Tuple
import logging

from BaseClasses import Region, Tutorial, ItemClassification, LocationProgressType, \
    MultiWorld
from worlds.AutoWorld import WebWorld, World
from worlds.Files import APPlayerContainer
from worlds.generic.Rules import add_item_rule
from worlds.LauncherComponents import launch_subprocess, components, Component, Type, icon_paths

from .Options import FF132GameOptions
from .EntranceShuffle import FF132AreaGraphLink, FF132AreaGraphNode, link_entrances, generate_entrance_rules, generate_area_graph

from .Items import FF132Item, item_data_table, item_table, filler_items, filler_weights
from .Locations import FF132Location, location_data_table, location_table
from .Regions import region_data_table
from .Rules import location_rule_data_table, entrance_rule_data_table, item_rule_data_table, location_trait_data_table
from .MetaRules import build_win_condition_rule
from .Events import event_data_table

from Utils import visualize_regions

class FF132Container(APPlayerContainer):
    """AP container for FF13-2 output, carrying mod JSON payload inside."""
    game: str = "Final Fantasy XIII-2"
    patch_file_ending: str = ".apff132"

    def __init__(self, *args: Any, data: Dict[str, Any] = None, **kwargs: Any) -> None:
        self.data = data or {}
        super().__init__(*args, **kwargs)

    def write_contents(self, opened_zipfile) -> None:
        # Write the JSON content used by the FF13-2 mod tool
        opened_zipfile.writestr("seed.json", json.dumps(self.data))
        # Write the AP manifest last
        super().write_contents(opened_zipfile)


def launch_client(*args):
    from .Client import launch
    launch_subprocess(launch, name="Final Fantasy XIII-2 Client", args=args)

icon_paths['ff132apicon'] = f"ap:{__name__}/data/icon.png"
components.append(Component("Final Fantasy XIII-2 Client", "FF132Client",
                            func=launch_client, component_type=Type.CLIENT,
                            game_name="Final Fantasy XIII-2", supports_uri=True, icon='ff132apicon'))

class FF132WebWorld(WebWorld):
    theme = "partyTime"

    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to playing Final Fantasy XIII-2 multiworld.",
        "English",
        "guide_en.md",
        "docs",
        ["MLSTRM"]
    )]

class FF132World(World):
    game = "Final Fantasy XIII-2"
    data_version = 1 # ???
    web = FF132WebWorld()
    options_dataclass = FF132GameOptions
    options: FF132GameOptions
    location_name_to_id = location_table
    item_name_to_id = item_table

    # UT Support
    ut_can_gen_without_yaml = True

    def __init__(self, world: MultiWorld, player: int):
        super().__init__(world, player)
        self.used_items = set()
        self.re_gen_data = {}
        self.origin_region_name = "Historia Crux"
        self.excluded_locations: Dict[str, tuple[str, int]] = {}
        self.area_graph = None
    
    def create_item(self, name: str) -> FF132Item:
        return FF132Item(name, item_data_table[name].classification, item_data_table[name].code, self.player)

    def create_items(self) -> None:
        logging.info("create items")
        self.used_items.clear()
        item_pool: List[FF132Item] = []
        # Start progression items
        progression_items = [name for name, data in item_data_table.items()
                             if data.classification & ItemClassification.progression and (not "DLC" in data.traits or self.options.allow_dlc_items)]

        for name in progression_items:
            # Ignore excluded locations since this was improperly picking up the initial wild artefact/shop level locations
            is_fixed = [val for val in location_data_table.keys() if location_data_table[val].fixed_item == name and location_data_table[val].classification != LocationProgressType.EXCLUDED]
            for fixed_key in is_fixed:
                for loc in [location for location in self.multiworld.get_locations(self.player) if location.name == fixed_key]:
                    loc.place_locked_item(self.create_item(name))
            if not is_fixed:
                is_event_grant = [val for val in event_data_table.keys() if event_data_table[val].item == name]
                if is_event_grant:
                    self.used_items.add(name)
                if not is_event_grant and not "Fixed" in item_data_table[name].traits:
                    for _ in range(item_data_table[name].duplicate_amount):
                        item_pool.append(self.create_item(name))                

        # Get count of non event locations
        non_events = len([location for location in self.multiworld.get_locations(self.player)
                          if location.name not in event_data_table.keys()])

        # Start with non-equipment useful items
        useful_items = [name for name, data in item_data_table.items()
                        if data.classification & ItemClassification.useful and
                        data.category not in ["Monster Crystal", "Weapon", "Map", "Accessory"] and
                        (not "DLC" in data.traits or self.options.allow_dlc_items)]

        # Add equipment to fill up half of the remaining pool
        all_equipment_items = [name for name, data in item_data_table.items()
                           if data.classification == ItemClassification.filler and
                           data.category in ["Monster Crystal", "Weapon", "Map", "Accessory"] and
                           (not "DLC" in data.traits or self.options.allow_dlc_items)]

        def get_remaining_count():
            val = non_events - len(item_pool)
            return val

        selected_count = (get_remaining_count() - len(useful_items)) // 2
        selected_equipment = self.multiworld.random.sample(all_equipment_items, selected_count)
        useful_items.extend(selected_equipment)

        self.add_to_pool(item_pool, useful_items)

        filler_count = get_remaining_count() - len([loc for loc in self.multiworld.get_locations(self.player) if loc.locked])

        # Add filler items to the pool
        for _ in range(filler_count):
            filler = self.get_filler_item_name()
            self.used_items.add(filler)
            item_pool.append(self.create_item(filler))

        # Set excluded location filler items
        for location_name, _ in self.excluded_locations.items():
            filler = self.get_filler_item_name(location_name)
            self.used_items.add(filler)

            item_name = filler
            count = item_data_table[filler].amount
            self.excluded_locations[location_name] = (item_name, count)

        self.multiworld.itempool += item_pool

    def add_to_pool(self, item_pool, items):
        for name in items:
            self.used_items.add(name)
            for _ in range(item_data_table[name].duplicate_amount):
                item_pool.append(self.create_item(name))

    def create_regions(self) -> None:
        logging.info("create regions")
        player = self.player
        multiworld = self.multiworld

        shuffleCrux = True if self.options.shuffle_historia_crux else False

        # Create regions
        for region_name in region_data_table.keys():
            region = Region(region_name, self.player, self.multiworld)
            self.multiworld.regions.append(region)

        # Setup exits on all regions
        if hasattr(multiworld, "re_gen_passthrough"):
            logging.info("has regen passthrough graph")
            self.area_graph = multiworld.re_gen_passthrough[self.game]["area_graph"] # type: ignore
        else:
            self.area_graph = generate_area_graph(shuffleCrux, self)

        link_entrances(multiworld, player, self.area_graph)

        # Add all locations
        for location_name, loc_data in location_data_table.items():
            # If it's excluded, add it to the excluded locations dictionary with an empty item
            if self.excluded_locations.get(location_name) is not None: #  and not self.options.fully_remote_items
                continue

            traits = location_trait_data_table[location_name]
            if not self.options.allow_dlc_locations.value and "DLC" in traits:
                continue

            region = self.multiworld.get_region(loc_data.region, self.player)
            region.add_locations({location_name: loc_data.address}, FF132Location)
            self.multiworld.get_location(location_name, self.player).progress_type = (
                self.get_loc_classification(location_name))

        # Add events in their respective regions
        for event_name, e_data in event_data_table.items():
            traits = location_trait_data_table[event_name]
            if  "DLC" in traits and not self.options.allow_dlc_locations.value:
                continue
            region = self.multiworld.get_region(e_data.region, self.player)
            region.locations.append(FF132Location(self.player, event_name, None, region))
        
    def get_loc_classification(self, location_name: str) -> LocationProgressType:
        location_data = location_data_table[location_name]
        return location_data.classification

    def get_filler_item_name(self, location_name: str = None) -> str:
        possible = [f for f in filler_items if (not "DLC" in item_data_table[f].traits or self.options.allow_dlc_items) and item_data_table[f].category not in ["Monster Crystal", "Weapon", "Map", "Accessory"]]

        possible_weights = [item_data_table[f].weight for f in possible]
        return self.multiworld.random.choices(possible, weights=possible_weights)[0]
    
    def set_rules(self) -> None:
        logging.info("set rules")
        # Set location rules
        for location in self.multiworld.get_locations(self.player):
            # Use location rule table if available
            if location.name in location_rule_data_table:
                # TODO: meta rules such as final boss access
                if location.name == "Access Final Bosses Event (1)":
                    self.set_rule(location, build_win_condition_rule(self))
                else:
                    self.set_rule(location, location_rule_data_table[location.name])

        # Set entrance rules
        generate_entrance_rules(self, self.multiworld, self.player, self.area_graph)

        # Set event locked items
        for event_name, e_data in event_data_table.items():
            traits = location_trait_data_table[event_name]
            if  "DLC" in traits and not self.options.allow_dlc_locations.value:
                continue
            location = self.multiworld.get_location(event_name, self.player)
            location.place_locked_item(self.create_event(e_data.item))

        # Set item rules
        for (location_name, rule) in item_rule_data_table.items():
            location = self.multiworld.get_location(location_name, self.player)
            add_item_rule(location, rule)
            add_item_rule(location, lambda i: i.player == self.player)

        # Completion condition.
        self.multiworld.completion_condition[self.player] = lambda state: state.has("Victory", self.player)

    def create_event(self, event_item: str) -> FF132Item:
        name = event_item
        return FF132Item(name, ItemClassification.progression, None, self.player)
    
    def generate_early(self) -> None:
        logging.info("generate early")
        self.handle_ut_yamlless(None)
        excluded_str_ids = set()
        # TODO: exclusions

        allowDLC = self.options.allow_dlc_locations

        # Add all excluded locations to the dictionary with an empty item
        for loc_name, loc_data in location_data_table.items():
            if loc_data.classification == LocationProgressType.EXCLUDED:
                excluded_str_ids.add(loc_data.str_id)
            if not allowDLC and "DLC" in location_trait_data_table[loc_name]:
                excluded_str_ids.add(loc_data.str_id)

        self.excluded_locations = {name: ("", 0) for str_id in excluded_str_ids
                                   if (name := next((name for name, data in location_data_table.items()
                                                     if data.str_id == str_id), None)) is not None}
        if None in self.excluded_locations:
            raise Exception("One or more excluded locations could not be found in the location data table.")

    def generate_output(self, output_directory: str) -> None:
        spheres: List[Dict[str, Any]] = []
        cur_sphere = 0
        for locations in self.multiworld.get_spheres():
            for loc in locations:
                if loc.player == self.player:
                    if loc.name in location_data_table.keys():
                        spheres.append({"id": location_data_table[loc.name].str_id,
                                        "sphere": cur_sphere})
                    elif loc.name in event_data_table.keys():
                        spheres.append({"id": loc.name[:loc.name.index(" Event ")],
                                        "item": event_data_table[loc.name].item,
                                        "sphere": cur_sphere})
            cur_sphere += 1

        # Build item placements for FF13-2 mod tool
        item_placements: List[Dict[str, Any]] = []
        for loc in self.multiworld.get_locations(self.player):
            if loc.name in event_data_table:
                continue
            # Only include locations that have an item placed
            if getattr(loc, "item", None) is None:
                continue
            item = loc.item
            src_player_name = self.multiworld.get_player_name(item.player)
            display_name = f"{src_player_name}'s {item.name}"
            item_placements.append({
                "id": location_data_table[loc.name].str_id,
                "name": display_name,
                "region": loc.parent_region.name,
                "address": location_data_table[loc.name].address
                # Add field for item id if item belongs to this player
            })

        # Build local item placements, starting with the initial equipment checks
        local_item_placements: List[Dict[str, Any]] = []
        
        # Add excluded locations with their filler items when AP is not handling them.
        if not self.options.fully_remote_items:
            for loc_name, (item_name, amount) in self.excluded_locations.items():
                if item_name == "" or amount == 0:
                    continue
                local_item_placements.append({
                    "location_id": location_data_table[loc_name].str_id,
                    "item_id": item_data_table[item_name].str_id,
                    "amount": amount
                })

        seed_name = self.multiworld.seed_name + "_" + self.multiworld.get_player_name(self.player)
        data = {
            "seed": seed_name,  # to identify the seed
            "type": "archipelago",  # to identify the seed type
            # Retain archipelago details for debugging/auxiliary tools
            "archipelago": {
                "world_version": self.world_version.as_simple_string(),
                # This is the "API" version not the world version - world specific bugs can be fixed/incremented safely without requiring a standalone patch
                "version": '0.3.1',
                "used_items": list(self.used_items),
                "spheres": spheres,
                "item_placements": item_placements,
                "local_item_placements": local_item_placements,
                "allow_dlc_items": bool(self.options.allow_dlc_items),
                "allow_dlc_locations": bool(self.options.allow_dlc_locations),
                "fully_remote_items": self.options.fully_remote_items.value,
                "area_graph": self.serialise_area_graph(),
                "win_condition": {
                    "type": self.options.win_condition.value,
                    "fragment_count": self.options.win_condition_fragment_hunt.value,
                    "require_final": self.options.win_condition_require_final.value
                }
            }
        }
        # Package output using an APPlayerContainer for consistency with other worlds
        mod_name = self.multiworld.get_out_file_name_base(self.player)
        container = FF132Container(
            path=os.path.join(output_directory, f"{mod_name}{FF132Container.patch_file_ending}"),
            player=self.player,
            player_name=self.multiworld.get_file_safe_player_name(self.player),
            server="",
            data=data,
        )
        container.write()

    def serialise_area_graph(self) -> Dict[str, Any]:
        out_dict = {}
        for key in self.area_graph.keys():
            links = []
            node = self.area_graph[key]
            for link in node.links:
                links.append({
                    "link_name": link.link_name,
                    "target_area": link.target_area
                })
            out_dict[key] = {
                "loc_x": node.loc_x,
                "loc_y": node.loc_y,
                "links": links
            }
        return out_dict


    def fill_slot_data(self) -> Dict[str, Any]:
        return {
            "options": {
                "fully_remote_items": self.options.fully_remote_items.value,
                "allow_dlc_items": self.options.allow_dlc_items.value,
                "win_condition": {
                    "type": self.options.win_condition.value,
                    "require_final": self.options.win_condition_require_final.value,
                    "frag_count": self.options.win_condition_fragment_hunt.value
                },
                "shuffle_crux": self.options.shuffle_historia_crux.value,
                "fixed_crux_start": self.options.fixed_crux_start.value,
                "allow_dlc_locations": self.options.allow_dlc_locations.value
            },
            "area_graph": self.serialise_area_graph()
        }

    # From Tunic implementation
    # For the universal tracker, doesn't get called in standard gen
    @staticmethod
    def interpret_slot_data(slot_data: Dict[str, Any]) -> Dict[str, Any]:
        logging.info("Slot data:")
        logging.info(json.dumps(slot_data))
        # returning slot_data so it regens, giving it back in multiworld.re_gen_passthrough
        interpreted = {
            "options": {
                "shuffle_historia_crux": slot_data["options"]["shuffle_crux"],
                "allow_dlc_items": slot_data["options"]["allow_dlc_items"],
                "fully_remote_items": slot_data["options"]["fully_remote_items"],
                "allow_dlc_locations": slot_data["options"]["allow_dlc_locations"],
                "fixed_crux_start": slot_data["options"]["fixed_crux_start"],
                "win_condition": slot_data["options"]["win_condition"]["type"],
                "win_condition_fragment_hunt": slot_data["options"]["win_condition"]["frag_count"],
                "win_condition_require_final": slot_data["options"]["win_condition"]["require_final"]
            },
            "area_graph": parse_area_graph(slot_data["area_graph"])
        }
        logging.info(json.dumps(interpreted))
        return interpreted
    
    def handle_ut_yamlless(self, slot_data: Optional[Dict[str, Any]]) -> None:
        logging.info("handling ut info")
        if not slot_data \
                and hasattr(self.multiworld, "re_gen_passthrough") \
                and isinstance(self.multiworld.re_gen_passthrough, dict) \
                and self.game in self.multiworld.re_gen_passthrough:
            slot_data = self.multiworld.re_gen_passthrough[self.game]

        if not slot_data:
            return None

        logging.info(json.dumps(slot_data))

        # Parse out any options that UT requires
        self.options.shuffle_historia_crux.value = slot_data["options"]["shuffle_historia_crux"]
        self.options.allow_dlc_items.value = slot_data["options"]["allow_dlc_items"]
        self.options.fully_remote_items.value = slot_data["options"]["fully_remote_items"]
        self.options.allow_dlc_locations.value = slot_data["options"]["allow_dlc_locations"]
        self.options.fixed_crux_start.value = slot_data["options"]["fixed_crux_start"]
        self.options.win_condition.value = slot_data["options"]["win_condition"]
        self.options.win_condition_fragment_hunt.value = slot_data["options"]["win_condition_fragment_hunt"]
        self.options.win_condition_require_final.value = slot_data["options"]["win_condition_require_final"]


def parse_area_graph(data: Dict[str, Any]) -> Dict[str, FF132AreaGraphNode]:
    out_dict = {}
    for key in data.keys():
        area_data = data[key]
        links = [FF132AreaGraphLink(link_name=f["link_name"],target_area=f["target_area"]) for f in area_data["links"]]
        node = FF132AreaGraphNode(links, area_data["loc_x"], area_data["loc_y"])
        out_dict[key] = node
    return out_dict