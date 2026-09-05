import asyncio
import time
from typing import List, Dict

import pymem

import ModuleUpdate
from Utils import async_start

from NetUtils import ClientStatus, NetworkItem
from CommonClient import gui_enabled, logger, get_base_parser, CommonContext, server_loop, ClientCommandProcessor, handle_url_arg

# TODO: relative imports - will need to ensure correct data
from .Items import item_data_table, inv_item_table

tracker_loaded = False
MEMORY_START_DELAY = 2.0

try:
    from worlds.tracker.TrackerClient import TrackerGameContext, TrackerCommandProcessor
    CommonContext = TrackerGameContext
    ClientCommandProcessor = TrackerCommandProcessor
    tracker_loaded = True
except ModuleNotFoundError:
    pass

ModuleUpdate.update()

class FF132StateCache:
    def __init__(self):
        self.in_main_menu = True
        self.key_items: Dict[str, int] = {}
        self.key_items_addresses: Dict[str, int] = {}
        self.rando_multi_name_address : int | None = None
        self.rando_multi_item_address : int | None = None
        self.rando_multi_item : str = None
        self.rando_multi_count_address : int | None = None
        self.rando_multi_count : int = 0
        self.in_normal_menu : bool = True


class FF132CommandProcessor(ClientCommandProcessor):
    def _cmd_debug(self):
        """Enables client debug logging for item granting to help diagnose problems - likely very spammy"""
        logger.info("Debug logging enabled")
        self.ctx.log_debug = True


    def __init__(self, ctx):
        super().__init__(ctx)


class FF132Context(CommonContext):
    command_processor = FF132CommandProcessor
    game = "Final Fantasy XIII-2"
    # Indicates you get items sent from other worlds.
    items_handling = 0b111
    tags = {"AP"}
    log_debug = False


    def __init__(self, server_address, password):
        super().__init__(server_address, password)
        self.server_connected = False
        self.ff132_connected = False
        self.ff132_game = None
        self.ff132_connected_at = None
        self.ap_save_ready_frames = 0
        self.slot_data = None
        self.game_state_cache = FF132StateCache()

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            await super().server_auth(password_requested)
        await self.get_username()
        await self.send_connect()

    async def connection_closed(self):
        self.server_connected = False
        self.reset_game_connection()
        await super(FF132Context, self).connection_closed()

    async def disconnect(self, allow_autoreconnect: bool = False):
        self.server_connected = False
        self.reset_game_connection()
        await super(FF132Context, self).disconnect()

    @property
    def endpoints(self):
        if self.server:
            return [self.server]
        else:
            return []

    async def shutdown(self):
        await super().shutdown()

    def reset_game_connection(self, message: str | None = None):
        if message is not None:
            logger.info(message)
        self.ff132_connected = False
        self.ff132_game = None
        self.ff132_connected_at = None
        self.ap_save_ready_frames = 0
        self.game_state_cache = FF132StateCache()

    def on_package(self, cmd: str, args: dict):
        if cmd in {"Connected"}:
            # Request data package for FF132
            asyncio.create_task(self.send_msgs([
                {"cmd": "GetDataPackage", "games": [self.game]}
            ]))
            # Track checked locations from server
            self.locations_checked = set(args.get("checked_locations", []))
            self.slot_data = args.get("slot_data", {})

        if cmd in {"RoomUpdate"}:
            self.find_game()
            if "checked_locations" in args:
                new_locations = set(args["checked_locations"])
                self.locations_checked |= new_locations

        if cmd in {"DataPackage"}:
            self.find_game()
            self.server_connected = True
            asyncio.create_task(self.send_msgs([{'cmd': 'Sync'}]))

        super().on_package(cmd, args)


    def make_gui(self):
        ui = super().make_gui()
        ui.logging_pairs = [
            ("Client","Archipelago")
        ]
        ui.base_title = "Archipelago FF13-2 Client"
        return ui  

    # Helpers for reading memory
    def read_u64(self, addr: int, use_base: bool = True) -> int:
        if use_base:
            return self.ff132_game.read_ulong(self.ff132_game.base_address + addr)
        else:
            return self.ff132_game.read_ulong(addr)
        
    def read_u32(self, addr: int, use_base: bool = True) -> int:
        if use_base:
            return self.ff132_game.read_uint(self.ff132_game.base_address + addr)
        else:
            return self.ff132_game.read_uint(addr)
        
    def write_u32(self, addr: int, value: int, use_base: bool = True) -> None:
        if use_base:
            self.ff132_game.write_uint(self.ff132_game.base_address + addr, value)
        else:
            self.ff132_game.write_uint(addr, value)

    def read_byte(self, addr: int, use_base: bool = True) -> int:
        if use_base:
            return int.from_bytes(self.ff132_game.read_bytes(self.ff132_game.base_address + addr, 1))
        else:
            return int.from_bytes(self.ff132_game.read_bytes(addr, 1))
        
    def write_byte(self, addr: int, value: int, use_base: bool = True) -> None:
        if use_base:
            self.ff132_game.write_bytes(self.ff132_game.base_address + addr, bytes([value]), 1)
        else:
            self.ff132_game.write_bytes(addr, bytes([value]), 1)

    def read_string(self, addr: int, max_len: int, use_base: bool = True) -> str:
        if use_base:
            return self.ff132_game.read_string(self.ff132_game.base_address + addr, max_len)
        else:
            return self.ff132_game.read_string(addr, max_len)   
        
    def write_string(self, addr: int, value: str, use_base: bool = True, null_extra_length = -1) -> None:
        if null_extra_length >= 0:
            value = value + ("\0" * (null_extra_length - len(value)))
        if use_base:
            self.ff132_game.write_string(self.ff132_game.base_address + addr, value)
        else:
            self.ff132_game.write_string(addr, value)

    def find_game(self, log_failure: bool = True):
        if not self.ff132_connected:
            try:
                self.ff132_game = pymem.Pymem(process_name="ffxiii2img")
                logger.info("You are now auto-tracking")
                logger.info("Hold L2 or R2 on the field to accept items")
                self.ff132_connected = True
                self.ff132_connected_at = time.monotonic()
                self.ap_save_ready_frames = 0
                self.game_state_cache = FF132StateCache()
            except Exception:
                self.reset_game_connection()
                if log_failure:
                    logger.info("Game is not open (Try running the client as an admin if already open).")

    def is_ap_save_loaded(self) -> bool:
        return all(self.game_state_cache.key_items.get(f"key_r_multi_{i}", 0) > 0 for i in range(3))

    def get_ap_num_collected(self) -> int:
        total = 0
        mult = 1
        for i in range(3):
            key = f"key_r_multi_{i}"
            count = self.game_state_cache.key_items.get(key, 0)
            if count > 0:
                count -= 1
            total += count * mult
            mult *= 50
        return total
    
    def set_ap_num_collected(self, num: int) -> None:
        if num < 0:
            num = 0
        elif num > 124999:
            num = 124999
        for i in range(3):
            key = f"key_r_multi_{i}"
            count = (num % 50) + 1
            self.game_state_cache.key_items[key] = count
            # Write to memory
            if key in self.game_state_cache.key_items_addresses:
                self.write_byte(self.game_state_cache.key_items_addresses[key] + 16, count, False)
            num //= 50

    async def give_items(self):
        if not self.ff132_connected:
            if self.log_debug:
                logger.info("Cannot grant items - not connected to game")
            return

        if self.game_state_cache.in_main_menu or not self.is_ap_save_loaded():
            if self.log_debug:
                logger.info("Cannot grant items - in main menu or save not loaded")
            return
        
        if not self.game_state_cache.rando_multi_item_address or not self.game_state_cache.rando_multi_count_address:
            if self.log_debug:
                logger.info("Cannot grant items - game state does not contain valid addresses")
            return
        
        try:
            if not self.game_state_cache.in_main_menu and not self.game_state_cache.in_normal_menu:
                if self.log_debug:
                    logger.info("Attempting item grant")
                #logger.info("Not in menu")
                # Send the next item in items_received using the index from get_ap_num_collected
                ap_num_collected = self.get_ap_num_collected()
                received : List[NetworkItem] = self.items_received
                added_count = self.game_state_cache.key_items.get("key_r_added", 0)
                multi_0 = self.game_state_cache.key_items.get("key_r_multi_0", 0)
                multi_1 = self.game_state_cache.key_items.get("key_r_multi_1", 0)
                multi_2 = self.game_state_cache.key_items.get("key_r_multi_2", 0)
                if self.log_debug:
                    logger.info(f"num collected {ap_num_collected}, received {len(received)}")
                    logger.info(f"added_count {added_count}, multi0 {multi_0} muli1 {multi_1} multi2 {multi_2}")
                if ap_num_collected < len(received) and (added_count > 0) and multi_0 > 0 and multi_1 > 0 and multi_2 > 0:
                    #logger.info("Checking received item")
                    item = received[ap_num_collected]
                    if item.item in inv_item_table:
                        item_name = inv_item_table[item.item]
                        item_info = item_data_table[item_name]

                        if self.log_debug:
                            logger.info(f"writing item name {item_info.str_id} amount {item_info.amount}")

                        amount = item_info.amount if not ("Fragment" in item_info.traits or "Graviton" in item_info.traits) else 0

                        # Only write the item if it is not an initial garb item
                        if item_name not in self.slot_data.get("initial_equipment", []):
                            if self.log_debug:
                                logger.info(f"Adding item {item_name} to receive")
                            # Write the item name and set count to the item amount
                            self.write_string(self.game_state_cache.rando_multi_item_address, item_info.str_id, False, 15)
                            self.write_u32(self.game_state_cache.rando_multi_count_address, amount, False)
                            if self.log_debug:
                                returned_id = self.read_string(self.game_state_cache.rando_multi_item_address, 15, False)
                                sanity_amount = self.read_u32(self.game_state_cache.rando_multi_count_address, False)
                                logger.info(f"Grant sanity check: {returned_id} amount {sanity_amount}")

                            # Set the key_r_added to 0 to indicate the game can add the item now
                            self.game_state_cache.key_items["key_r_added"] = 0
                            if "key_r_added" in self.game_state_cache.key_items_addresses:
                                self.write_byte(self.game_state_cache.key_items_addresses["key_r_added"] + 16, 0, False)
                            else:
                                if self.log_debug:
                                    logger.info("Unable to resolve key_r_added address, game will not consume the item")
                        else:
                            # Skip this item and mark it as collected
                            self.set_ap_num_collected(ap_num_collected + 1)
                            if self.log_debug:
                                logger.info("Item was skipped due to being marked as initial")
                            

                        # logger.debug(f"Received {item_name}.")
                    elif self.log_debug:
                        logger.info("Attempted to grant item with code {ap_num_collected}")
                # After loading a save, it's possible it's in a state where key_r_added is 0 but no item is set to be added
                elif self.game_state_cache.key_items.get("key_r_added", 0) == 0 and self.game_state_cache.rando_multi_count == 32500 and self.game_state_cache.key_items.get("key_r_multi_0", 0) > 0 and self.game_state_cache.key_items.get("key_r_multi_1", 0) > 0 and self.game_state_cache.key_items.get("key_r_multi_2", 0) > 0:
                    # Set key_r_added to 1
                    if "key_r_added" in self.game_state_cache.key_items:
                        self.game_state_cache.key_items["key_r_added"] = 1
                        if "key_r_added" in self.game_state_cache.key_items_addresses:
                            self.write_byte(self.game_state_cache.key_items_addresses["key_r_added"] + 16, 1, False)

        except Exception as e:
            self.reset_game_connection()
            logger.info(e)

    async def ff132_check_locations(self):
        if self.game_state_cache.in_main_menu or not self.ff132_connected or not self.is_ap_save_loaded():
            return
        
        # Victory, check if the key item key_r_victory is present
        if self.game_state_cache.key_items.get("key_r_victory", 0) > 0 and not self.finished_game:
            await self.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
            self.finished_game = True

        locations : List[int] = []

        # Check for checked locations and mark them as checked in-game
        try:
            # Loop key items and check if their count is < 50
            # if so, get index from the name key_r_ap_#### and get the location at that index
            items = list(self.game_state_cache.key_items.items())
            for idx in range(len(items)):
                name, count = items[idx]
                if name.startswith("key_r_ap_") and count < 50:
                    index_str = name[len("key_r_ap_"):]
                    if index_str.isdigit():
                        index = int(index_str)
                        # Set count to 75 to mark as checked
                        self.write_byte(self.game_state_cache.key_items_addresses[name] + 16, 75, False)

                        if index not in self.locations_checked:
                            locations.append(index)

            await self.check_locations(locations)
        except Exception as e:
            self.reset_game_connection()
            logger.info(e)

    async def update_game_state_cache(self):
        if not self.ff132_connected:
            return
        
        new_cache = FF132StateCache()
        try:
            p_header = self.read_u64(0x211E5AC)
            header_val = self.read_string(p_header+0x11b0, 5, False)
            if not header_val or header_val != "white":
                self.game_state_cache = FF132StateCache()
                return
            
            p_inventory_start = self.read_u64(self.read_u64(0x04D34A84)+0x1C, False)
            p_key_temp = p_inventory_start
            #item, ability, ???, material, KEY
            for i in range(4):
                block_size =self.read_u64(p_key_temp+0x8, False)
                p_key_temp = p_key_temp + block_size + 0x10
            p_keyitems_start = p_key_temp

            # Locate Zone.getCurrentState()
            temp_ptr = self.read_u64(0x212a15c, True)
            temp_ptr = self.read_u64(temp_ptr + 0x10, False)
            temp_ptr = self.read_u64(temp_ptr + 0x30, False)
            temp_ptr = self.read_u64(temp_ptr + 0x50, False)
            zone_curr_state = self.read_byte(temp_ptr, False)
            #logger.info(f"ptr chain: 0x212a15c -> {temp_ptr} - {zone_curr_state}")

            new_cache.in_main_menu = (zone_curr_state == 0)
            new_cache.in_normal_menu = (zone_curr_state not in [3, 78])

            if not new_cache.in_main_menu:
                # Read entries until we hit an empty name or 200 entries
                key_items_ptr = p_keyitems_start + 0x10
                try:
                    key_items: Dict[str, int] = {}
                    key_items_addresses: Dict[str, int] = {}
                    # bag size is 130 (TODO read this out of data rather than assuming just in case...)
                    for i in range(130):
                        entry = key_items_ptr + (24 * i)
                        name = self.read_string(entry, 16, False)
                        if not name or name == "":
                            continue
                        count = self.read_byte(entry + 16, False)
                        if name and name != "":
                            key_items[name] = count
                            key_items_addresses[name] = entry

                    # Store into cache without replacing the cache object
                    new_cache.key_items = key_items
                    new_cache.key_items_addresses = key_items_addresses
                except Exception as e:
                    self.reset_game_connection()
                    logger.info(e)
                    return
            #else:
                #logger.info("In main menu")

            # Calculate and cache the ran_multi/rando_multi addresses (treasure strings block)
            # Only scan if we don't already have it
            if (not self.game_state_cache.rando_multi_item_address
                or not self.game_state_cache.rando_multi_name_address
                or not self.game_state_cache.rando_multi_count_address):
                # TODO: inventory addresses need validating/changing
                ptr1 = self.read_u64(0x212A158, True)
                treasures_start_ptr = self.read_u64(ptr1 + 0x1E0, False)

                name_addr = self.game_state_cache.rando_multi_name_address or 0
                item_addr = self.game_state_cache.rando_multi_item_address or 0
                first_str = ""
                if treasures_start_ptr and (not name_addr or not item_addr):
                    for i in range(50000):
                        try:
                            addr = treasures_start_ptr + i
                            first_char = self.read_string(addr, 1, False)
                            if first_char != "r":
                                continue
                            s = self.read_string(addr, 16, False)
                            if len(first_str) == 0 and len(s) > 0:
                                first_str = s
                            if s == "ran_multi":
                                if self.log_debug:
                                    logger.info("found name addr")
                                name_addr = addr
                            elif s == "rando_findstrin":
                                if self.log_debug:
                                    logger.info("found findstr addr")
                                item_addr = addr
                            if name_addr and item_addr:
                                break
                        except Exception:
                            continue

                new_cache.rando_multi_name_address = name_addr
                # Special case for the item address, as we use the findstring before the actual item data
                # This prevents issues where the client needs to restart but the item data changed
                new_cache.rando_multi_item_address = (item_addr + 16) if item_addr else 0

                count_addr = 0

                # Using the ran_multi name address, read pointer at +16 for the count (where 9999 is written)
                if name_addr:
                    try:
                        count_addr = self.read_u64(name_addr + 16, False) or 0
                        new_cache.rando_multi_count_address = count_addr
                    except Exception:
                        new_cache.rando_multi_count_address = 0
                elif self.log_debug:
                    logger.info(f"Unable to resolve name addr - first item name resolved to {first_str}")
                
                #logger.info(f"ptrs, name {hex(name_addr)}, item {hex(item_addr + 16 + 1)}, count {hex(count_addr)}")
            else:
                new_cache.rando_multi_name_address = self.game_state_cache.rando_multi_name_address
                new_cache.rando_multi_item_address = self.game_state_cache.rando_multi_item_address
                new_cache.rando_multi_count_address = self.game_state_cache.rando_multi_count_address

            new_cache.rando_multi_item = self.read_string(new_cache.rando_multi_item_address, 16, False) if new_cache.rando_multi_item_address else None
            new_cache.rando_multi_count = self.read_u32(new_cache.rando_multi_count_address, False) if new_cache.rando_multi_count_address else 0

            ## # Log key items list for debugging
            #logger.info(f"FF132: Key Items: {new_cache.key_items}")
            ## logger.info(f"LRFF13: Max EP: {new_cache.max_ep}")
            ## # Log the rando_multi item current value and the count
            if self.log_debug:
                logger.info(f"FF132: Rando Multi Item: {new_cache.rando_multi_item}")
                logger.info(f"FF132: Rando Multi Count: {new_cache.rando_multi_count}")

            self.game_state_cache = new_cache
        except Exception as e:
            self.reset_game_connection()
            logger.info(e)


async def ff132_watcher(ctx: FF132Context):
    while not ctx.exit_event.is_set():
        try:
            if ctx.ff132_connected and ctx.server_connected:
                if ctx.ff132_connected_at and time.monotonic() - ctx.ff132_connected_at < MEMORY_START_DELAY:
                    await asyncio.sleep(0.5)
                    continue
                await ctx.update_game_state_cache()
                if ctx.game_state_cache.in_main_menu or not ctx.is_ap_save_loaded():
                    ctx.ap_save_ready_frames = 0
                    await asyncio.sleep(0.5)
                    continue
                ctx.ap_save_ready_frames += 1
                if ctx.ap_save_ready_frames < 2:
                    await asyncio.sleep(0.5)
                    continue
                await ctx.ff132_check_locations()
                await ctx.give_items()
            elif not ctx.ff132_connected and ctx.server_connected:
                ctx.find_game(log_failure=False)
        except Exception as e:
            ctx.reset_game_connection()
            logger.info(e)
        await asyncio.sleep(0.5)


def launch(*launch_args):
    async def main(args_in):
        ctx = FF132Context(args_in.connect, args_in.password)
        ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
        if tracker_loaded:
            ctx.run_generator()
        if gui_enabled:
            ctx.run_gui()
        ctx.run_cli()
        progression_watcher = asyncio.create_task(
            ff132_watcher(ctx), name="FF132ProgressionWatcher")

        await ctx.exit_event.wait()
        ctx.server_address = None

        await progression_watcher

        await ctx.shutdown()

    import colorama

    parser = get_base_parser(description="Final Fantasy XIII-2 Client, for text interfacing.")
    parser.add_argument("url", default="", type=str, nargs="?", help="Archipelago connection url")

    args, rest = parser.parse_known_args(launch_args)
    args = handle_url_arg(args, parser)
    colorama.init()
    asyncio.run(main(args))
    colorama.deinit()