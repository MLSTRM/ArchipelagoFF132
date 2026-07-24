from random import Random
from typing import NamedTuple, Self, Optional
import logging

from BaseClasses import MultiWorld
from worlds.AutoWorld import World

from .Regions import region_data_table
from .Rules import entrance_rule_data_table

class FF132AreaGraphLink(NamedTuple):
    link_name: str
    target_area: str

class FF132AreaGraphNode(NamedTuple):
    links: list[FF132AreaGraphLink]
    loc_x: int
    loc_y: int

def generate_area_graph(shuffle: bool, world: World):
    # Do some stuff
    area_graph = generate_crux_graph(world) if shuffle else generate_vanilla_graph()
    return area_graph

def link_entrances(multiworld: MultiWorld, player: int, area_graph: dict[str, FF132AreaGraphNode]):
    
    # Validate exit placement with shuffled graph
    for region_name, data in region_data_table.items():
        region = multiworld.get_region(region_name, player)
        if region_name in area_graph:
            region.add_exits(data.connecting_regions + [o.target_area for o in area_graph[region_name].links])
    # Once the graph is built, setup the entrance links
    # Also need to bake in the structure to the grid
    # for crux placement later on.
    # Finally an excuse to do crux "plando" for ease of import here
    return area_graph

def generate_entrance_rules(world: World, multiworld: MultiWorld, player: int, area_graph: dict[str, FF132AreaGraphNode]):
    # Set entrance rules (validate with shuffled)
    for region in multiworld.regions:
        if region.player != player:
            continue
        for entrance in region.exits:
            # TODO: check this doesn't break now that crux is included in graph
            # TODO: map in area graph between link name and area name
            # lookup requirements based on fake check logic in entrance_rule_data_table (rough below)
            if entrance.parent_region and entrance.connected_region and entrance.parent_region.name in area_graph:
                match_links = [i for i in area_graph[entrance.parent_region.name].links
                    if i.target_area == entrance.connected_region.name]
                for link in match_links:
                    entrance_tuple = (entrance.parent_region.name, link.link_name)
                    if entrance_tuple in entrance_rule_data_table:
                        world.set_rule(entrance, entrance_rule_data_table[entrance_tuple])


def generate_vanilla_graph() -> dict[str, FF132AreaGraphNode]:
    return {
        'Historia Crux': FF132AreaGraphNode(
            loc_y=-1, loc_x=-1,
            links=[
                 FF132AreaGraphLink('Start area', 'h_hm_AD0003'),
                 FF132AreaGraphLink('Start DLC', 'h_zz_NA0970')       
            ]
        ),
        # DLC regions
        'h_zz_NA0970': FF132AreaGraphNode(
            loc_x=1, loc_y=5,
            links=[
                 FF132AreaGraphLink('hs_hmaa11_va','h_va_NA0001'),
                 FF132AreaGraphLink('hs_hmaa12_cl','h_cl_NA0001'),
                 FF132AreaGraphLink('hs_hmaa13_cs','h_cs_NA0001')
            ]
        ),
        'h_va_NA0001': FF132AreaGraphNode(
             loc_x=1, loc_y=6, links=[]
        ),
        'h_cl_NA0001': FF132AreaGraphNode(
             loc_x=0, loc_y=5, links=[]
        ),
        'h_cs_NA0001': FF132AreaGraphNode(
             loc_x=0, loc_y=4, links=[]
        ),
        # Main crux
        'h_hm_AD0003': FF132AreaGraphNode(
             loc_x=2, loc_y=5,
             links=[FF132AreaGraphLink('hs_hmaa01_bj','h_bj_AD0005')]
             ),
        'h_bj_AD0005': FF132AreaGraphNode(
             loc_x=3, loc_y=5,
             links=[FF132AreaGraphLink('hs_bjaa02_zz','h_zz_NA0910'),
                    FF132AreaGraphLink('hs_bjaa01_gy','h_gy_AD0010'),
                    FF132AreaGraphLink('hs_bjaa03_bj','h_bj_AD0300')]
        ),
        'h_gy_AD0010': FF132AreaGraphNode(
             loc_x=3, loc_y=6,
             links=[FF132AreaGraphLink('hs_gyaa01_gw','h_gw_AD0200')]
        ),
        'h_gw_AD0200': FF132AreaGraphNode(
             loc_x=4, loc_y=7,
             links=[FF132AreaGraphLink('hs_gwca01_zz','h_zz_NA0920')]
        ),
        'h_zz_NA0920': FF132AreaGraphNode(
             loc_x=5, loc_y=7,
             links=[FF132AreaGraphLink('hs_gwca92_gw','h_gw_AD0900'),
                    FF132AreaGraphLink('hs_gwca01_gh','h_gh_AD0010')]
        ),
        'h_gw_AD0900': FF132AreaGraphNode(
             loc_x=5, loc_y=8, links=[]
        ),
        'h_gh_AD0010': FF132AreaGraphNode(
             loc_x=6, loc_y=7,
             links=[FF132AreaGraphLink('hs_ghaa01_cs','h_cs_NA0000'),
                    FF132AreaGraphLink('hs_ghaa02_gt','h_gt_AD0300')]
        ),
        'h_gt_AD0300': FF132AreaGraphNode(
             loc_x=6, loc_y=8, links=[]
        ),
        'h_cs_NA0000': FF132AreaGraphNode(
             loc_x=5, loc_y=6, links=[]
        ),
        'h_bj_AD0300': FF132AreaGraphNode(
             loc_x=2, loc_y=4,
             links=[FF132AreaGraphLink('hs_bjda01_gy','h_gy_AD0200')]
        ),
        'h_gy_AD0200': FF132AreaGraphNode(
             loc_x=0, loc_y=3, links=[]
        ),
        'h_zz_NA0910': FF132AreaGraphNode(
             loc_x=4, loc_y=5,
             links=[FF132AreaGraphLink('hs_bjaa91_gd','h_gd_NA0900'),
                    FF132AreaGraphLink('hs_bjaa02_sn','h_sn_AD0300')]
        ),
        'h_gd_NA0900': FF132AreaGraphNode(
             loc_x=4, loc_y=6, links=[]
        ),
        'h_sn_AD0300': FF132AreaGraphNode(
             loc_x=5, loc_y=5,
             links=[FF132AreaGraphLink('hs_snda01_zz','h_zz_NA0930'),
                    FF132AreaGraphLink('hs_snda02_gd','h_gd_NA0000'),
                    FF132AreaGraphLink('hs_snda03_ac','h_sp_NA0001')]
        ),
        'h_gd_NA0000': FF132AreaGraphNode(
             loc_x=4, loc_y=4,
             links=[FF132AreaGraphLink('hs_gdza01_vp','h_vp_AD0200')]
        ),
        'h_vp_AD0200': FF132AreaGraphNode(
             loc_x=4, loc_y=3, links=[]
        ),
        'h_zz_NA0930': FF132AreaGraphNode(
             loc_x=6, loc_y=5,
             links=[FF132AreaGraphLink('hs_snda93_sn','h_sn_AD0900'),
                    FF132AreaGraphLink('hs_snda01_cl','h_cl_NA0000')]
        ),
        'h_sn_AD0900': FF132AreaGraphNode(
             loc_x=5, loc_y=4, links=[]
        ),
        'h_cl_NA0000': FF132AreaGraphNode(
             loc_x=7, loc_y=5, links=[]
        ),
        'h_sp_NA0001': FF132AreaGraphNode(
             loc_x=6, loc_y=6,
             links=[FF132AreaGraphLink('hs_spza02_ac','h_ac_AD0400')]
        ),
        'h_ac_AD0400': FF132AreaGraphNode(
             loc_x=7, loc_y=6,
             links=[FF132AreaGraphLink('hs_acea01_gt','h_gt_AD0200'),
                    FF132AreaGraphLink('hs_acea02_gy','h_gy_AD0100')]
        ),
        'h_gy_AD0100': FF132AreaGraphNode(
             loc_x=8, loc_y=7,
             links=[FF132AreaGraphLink('hs_gyba01_sn','h_sn_AD0400')]
        ),
        'h_sn_AD0400': FF132AreaGraphNode(
             loc_x=9, loc_y=8, links=[]
        ),
        'h_gt_AD0200': FF132AreaGraphNode(
             loc_x=8, loc_y=6,
             links=[FF132AreaGraphLink('hs_gtca01_zz','h_zz_NA0940'),
                    FF132AreaGraphLink('hs_gtca02_gw','h_gw_AD0300')]
        ),
        'h_gw_AD0300': FF132AreaGraphNode(
             loc_x=8, loc_y=5,
             links=[FF132AreaGraphLink('hs_gwda01_gw','h_gw_AD0400')]
        ),
        'h_gw_AD0400': FF132AreaGraphNode(
             loc_x=8, loc_y=4, links=[]
        ),
        'h_zz_NA0940': FF132AreaGraphNode(
             loc_x=9, loc_y=6,
             links=[FF132AreaGraphLink('hs_gtca94_gt','h_gt_AD0900'),
                    FF132AreaGraphLink('hs_gtca01_aa','h_aa_AD0400')]
        ),
        'h_gt_AD0900': FF132AreaGraphNode(
             loc_x=10, loc_y=7, links=[]
        ),
        'h_aa_AD0400': FF132AreaGraphNode(
             loc_x=10, loc_y=6,
             links=[FF132AreaGraphLink('hs_aaea01_vp','h_vp_AD0010'),
                    FF132AreaGraphLink('hs_aaea02_sp','h_sp_NA0100')]
        ),
        'h_vp_AD0010': FF132AreaGraphNode(
             loc_x=11, loc_y=7, links=[]
        ),
        'h_sp_NA0100': FF132AreaGraphNode(
             loc_x=10, loc_y=5,
             links=[FF132AreaGraphLink('hs_spza03_hp','h_hp_AD0003')]
        ),
        'h_hp_AD0003': FF132AreaGraphNode(
             loc_x=10, loc_y=5,
             links=[FF132AreaGraphLink('hs_hpaa01_zz','h_zz_NA0950')]
        ),
        'h_zz_NA0950': FF132AreaGraphNode(
             loc_x=11, loc_y=5,
             links=[FF132AreaGraphLink('hs_hpaa95_hm','h_hm_AD0900'),
                    FF132AreaGraphLink('hs_hpaa01_dd','h_dd_AD0700')]
        ),
        'h_hm_AD0900': FF132AreaGraphNode(
             loc_x=10, loc_y=4, links=[]
        ),
        'h_dd_AD0700': FF132AreaGraphNode(
             loc_x=12, loc_y=5,
             links=[FF132AreaGraphLink('hs_ddha02_bj','h_bj_AD0100'),
                    FF132AreaGraphLink('hs_ddha01_zz','h_zz_NA0960')]
        ),
        'h_bj_AD0100': FF132AreaGraphNode(
             loc_x=12, loc_y=4, links=[]
        ),
        'h_zz_NA0960': FF132AreaGraphNode(
             loc_x=13, loc_y=5,
             links=[FF132AreaGraphLink('hs_ddha96_dd','h_dd_NA0900'),
                    FF132AreaGraphLink('hs_ddha01_hm','h_hm_AD0700')]
        ),
        'h_dd_NA0900': FF132AreaGraphNode(
             loc_x=14, loc_y=6, links=[]
        ),
        'h_hm_AD0700': FF132AreaGraphNode(
             loc_x=14, loc_y=5,
             links=[FF132AreaGraphLink('hs_hmha01_ac','h_ac_AD0500')]
        ),
        'h_ac_AD0500': FF132AreaGraphNode(
             loc_x=15, loc_y=6,
             links=[FF132AreaGraphLink('hs_acfa01_zz','h_zz_NA0980')]
        ),
        'h_zz_NA0980': FF132AreaGraphNode(
             loc_x=16, loc_y=6,
             links=[FF132AreaGraphLink('hs_acfa01_va','h_va_NA0000')]
        ),
        'h_va_NA0000': FF132AreaGraphNode(
             loc_x=17, loc_y=6, links=[]
        )
    }

class TreeNode:
    name: str
    children: list[Self]
    parent: Optional[Self]
    def __init__(self):
        self.children = []

gate_table = {
    'h_hm_AD0003': ['hs_hmaa01_bj'],
    'h_hm_AD0700': ['hs_hmha01_ac'],
    'h_hp_AD0003': ['hs_hpaa01_zz'],
    'h_bj_AD0005': ['hs_bjaa02_zz','hs_bjaa01_gy','hs_bjaa03_bj'],
    'h_bj_AD0300': ['hs_bjda01_gy'],
    'h_gy_AD0010': ['hs_gyaa01_gw'],
    'h_gy_AD0100': ['hs_gyba01_sn'],
    'h_gh_AD0010': ['hs_ghaa01_cs','hs_ghaa02_gt'],
    'h_gw_AD0200': ['hs_gwca01_zz'],
    'h_gw_AD0300': ['hs_gwda01_gw'],
    'h_sn_AD0300': ['hs_snda01_zz','hs_snda03_ac','hs_snda02_gd'],
    'h_gd_NA0000': ['hs_gdza01_vp'],
    'h_ac_AD0400': ['hs_acea01_gt','hs_acea02_gy'],
    'h_ac_AD0500': ['hs_acfa01_zz'],
    'h_aa_AD0400': ['hs_aaea02_sp','hs_aaea01_vp'],
    'h_gt_AD0200': ['hs_gtca01_zz','hs_gtca02_gw'],
    'h_dd_AD0700': ['hs_ddha01_zz','hs_ddha02_bj'],
    'h_sp_NA0001': ['hs_spza02_ac'],
    'h_sp_NA0100': ['hs_spza03_hp'],
    'h_zz_NA0910': ['hs_bjaa91_gd','hs_bjaa02_sn'],
    'h_zz_NA0920': ['hs_gwca92_gw','hs_gwca01_gh'],
    'h_zz_NA0930': ['hs_snda93_sn','hs_snda01_cl'],
    'h_zz_NA0940': ['hs_gtca94_gt','hs_gtca01_aa'],
    'h_zz_NA0950': ['hs_hpaa95_hm','hs_hpaa01_dd'],
    'h_zz_NA0960': ['hs_ddha96_dd','hs_ddha01_hm'],
    'h_zz_NA0970': ['hs_hmaa11_va','hs_hmaa12_cl','hs_hmaa13_cs'],
    'h_zz_NA0980': ['hs_acfa01_va'],
}

fixed_links = {
    'h_hp_AD0003': ['h_zz_NA0950'],
    'h_bj_AD0005': ['h_zz_NA0910'],
    'h_gh_AD0010': ['h_cs_NA0000'],
    'h_gw_AD0200': ['h_zz_NA0920'],
    'h_sn_AD0300': ['h_zz_NA0930','h_sp_NA0001'],
    'h_ac_AD0500': ['h_zz_NA0980'],
    'h_aa_AD0400': ['h_sp_NA0100'],
    'h_gt_AD0200': ['h_zz_NA0940'],
    'h_dd_AD0700': ['h_zz_NA0960'],
    'h_sp_NA0100': ['h_hp_AD0003'],
    'h_zz_NA0910': ['h_gd_NA0900'],
    'h_zz_NA0920': ['h_gw_AD0900'],
    'h_zz_NA0930': ['h_sn_AD0900'],
    'h_zz_NA0940': ['h_gt_AD0900'],
    'h_zz_NA0950': ['h_hm_AD0900'],
    'h_zz_NA0960': ['h_dd_NA0900'],
    'h_zz_NA0980': ['h_va_NA0000'],
}

fixed_inbound = ['h_va_NA0000', 'h_hm_AD0900', 'h_hp_AD0003', 'h_gw_AD0900', 'h_sn_AD0900', 'h_gd_NA0900',
                 'h_cs_NA0000', 'h_gt_AD0900', 'h_dd_NA0900', 'h_sp_NA0001', 'h_sp_NA0100', 
                 'h_zz_NA0910', 'h_zz_NA0920', 'h_zz_NA0930', 'h_zz_NA0940', 'h_zz_NA0950',
                 'h_zz_NA0960', 'h_zz_NA0970', 'h_zz_NA0980']

def generate_crux_graph(world: World):
    nodes: dict[str, TreeNode] = {}
    coordMap: dict[tuple[int,int], str] = {}
    locations = generate_vanilla_graph().keys()
    for location in locations:
        if location == 'Historia Crux':
            continue
        node = TreeNode()
        node.name = location
        nodes[location] = node
    rootNode: TreeNode
    unplacedStarter = list(nodes.keys())
    unplacedStarter.remove('h_zz_NA0970')
    if not world.options.allow_dlc_locations:
        unplacedStarter.remove('h_cl_NA0001')
        unplacedStarter.remove('h_va_NA0001')
        unplacedStarter.remove('h_cs_NA0001')
    startingCoords = (2,6)
    attempts = 0
    finalPlacement: dict[tuple[int,int],str] = {}
    allowDLC = world.options.allow_dlc_locations.value
    while True:
        unplaced = list(unplacedStarter)
        expectedCount = len(nodes)
        expectedCount -= 1 # To account for dlc node
        if not allowDLC:
            expectedCount -= 3

        if world.options.fixed_crux_start.value > 0:
            unplaced.remove('h_hm_AD0003')
            coordMap[startingCoords] = 'h_hm_AD0003'
            rootNode = nodes['h_hm_AD0003']
            if world.options.fixed_crux_start.value > 1:
                unplaced.remove('h_bj_AD0005')
                coordMap[(startingCoords[0]+1,startingCoords[1])] = 'h_bj_AD0005'
                rootNode = nodes['h_bj_AD0005']
                nodes['h_hm_AD0003'].children.append(rootNode)
                rootNode.parent = nodes['h_hm_AD0003']
                expectedCount -= 1
        else:
            # Various areas don't make for workable initial picks, especially if dlc shuffle is off.
            # So cull the list up front into a more sensible set.
            allowed_initial = [
                'h_hm_AD0003', 'h_bj_AD0005', 'h_bj_AD0300',
                'h_gy_AD0010', 'h_gy_AD0100', 'h_gh_AD0010',
                'h_gd_NA0000', 'h_aa_AD0400', 'h_sn_AD0300'
                # Oerba banned due to needing mog level for most things
            ]
            initial = world.random.choice(allowed_initial)
            unplaced.remove(initial)
            coordMap[startingCoords] = initial
            rootNode = nodes[initial]
        
        if allowDLC:
            rootNode.children.append(nodes['h_zz_NA0970'])
            nodes['h_zz_NA0970'].parent = rootNode
            expectedCount += 1
        
        expectedCount -= 1

        logging.info(f"Attempting to place {len(unplaced)} starting on {(rootNode.name)}")

        (success, added, remaining, nowOpen) = try_place_children(
            rootNode, startingCoords, coordMap, 0, 0,
            unplaced, nodes, 1.0,
            1 if allowDLC else 0,
            1 if allowDLC else 0,
            world.random)
        if success and len(added) == expectedCount and len(remaining) == 0:
            finalPlacement = added
            coordMap = finalPlacement
            rootLocation = rootNode.name
            break
        else:
            attempts += 1
           # logging.info(f"placed {len(added)} of {len(nodes)} (expected {expectedCount}) remaining {len(remaining)}")
            for node in nodes.values():
                node.children.clear()
                node.parent = None
            if attempts > 10:
                raise Exception("Unable to generate within required attempts!")

    # Then make the actual final dict as required
    final_graph = {
        'Historia Crux': FF132AreaGraphNode(
            loc_y=-1, loc_x=-1,
            links=[
                 FF132AreaGraphLink('Start area', rootLocation), # type: ignore
                 FF132AreaGraphLink('Start DLC', 'h_zz_NA0970')
            ]
        ),
    }
    for node in nodes.values():
        coordMatch = [key for key in coordMap.keys() if coordMap[key] == node.name]
        if not coordMatch:
            # Doesn't actually appear on the crux
            if node.name == 'h_hp_AD0003':
                coordMatch = [(-1,-1)]
            # If DLC isn't enabled then the nodes won't have coordinates
            elif not allowDLC and node.name in ['h_cl_NA0001', 'h_va_NA0001', 'h_cs_NA0001', 'h_zz_NA0970']:
                coordMatch = [(-1, -1)]
            else:
                raise Exception(f"Found node {node.name} with no coordinates!")
        (x,y) = coordMatch[0]
        final_graph[node.name] = FF132AreaGraphNode(
            loc_x=x, loc_y=y, links=map_links_for_area(node.name, node.children, node.name == rootLocation)
        )
    
    # Validate this looks correct
    return final_graph

def map_links_for_area(area: str, links: list[TreeNode], isRoot: bool) -> list[FF132AreaGraphLink]:
    out = []
    offset = 0
    for idx, link in enumerate(links):
        if isRoot and link.name == 'h_zz_NA0970':
            offset = -1
            continue
        link_name = gate_table[area][idx + offset]
        out.append(FF132AreaGraphLink(
            link_name=link_name,
            target_area=link.name))
    return out

def try_place_children(root: TreeNode, coords: tuple[int, int], placed: dict[tuple[int, int], str],
                       incoming_dir: int, depth: int, remaining: list[str], allNodes: dict[str, TreeNode],
                       branch_factor: float, openOrig: int, dlc_enabled: int, random: Random) -> tuple[bool, dict[tuple[int, int], str], list[str], int]:
    open_branches = openOrig
    area_links = gate_table.get(root.name, [])
    if not area_links:
        return (True, placed, remaining, openOrig - 1)
    
    open_branches += len(area_links) - 1
    if depth == 0 and dlc_enabled:
        open_branches += 1
    
    if len(root.children) > 0 and depth > 0:
        raise Exception(f"Node {root.name} already has children set! {[n.name for n in root.children]}")
    
    new_placement = dict(placed)
    new_remaining = list(remaining)
    ordered_pref = [node.name for node in root.children]
    root.children.clear()

    if root.name in fixed_links:
        fixed = fixed_links[root.name]
        for f in fixed:
            ordered_pref.append(f)
            # TODO: why is this unstable?
            if f in new_remaining:
                new_remaining.remove(f)
    
    if depth >= 8 and 'h_aa_AD0400' in new_remaining:
        ordered_pref.append('h_aa_AD0400')
        new_remaining.remove('h_aa_AD0400')
    
    remaining_choices = list([r for r in new_remaining if not r in fixed_inbound])

    to_place = len(area_links)

    if depth == 0 and dlc_enabled:
        to_place += 1
    
    if len(ordered_pref) + len(remaining_choices) < to_place:
        # logging.info(f"Ran out of placeable locations as children for node {root.name} at depth {depth}. placed {len(placed)}, open branches {open_branches}" + 
                     # f"preference {ordered_pref} outgoing {len(area_links)} remaining {new_remaining}")
        # logging.info(f"{[(p.name, len(p.children)) for p in allNodes.values() if p.name in placed.values()]}")
        return (False, placed, remaining, openOrig)

    remaining_terminal = [r for r in remaining_choices if not (gate_table.get(r, []))]
    remaining_non_terminal_count = len(remaining_choices) - len(remaining_terminal)

    removal_reasons = {}

    while len(ordered_pref) < to_place and len(remaining_choices) > 0:
        selection = select_weighted(remaining_choices, branch_factor, random)
        selection_links = gate_table.get(selection, [])
        if selection in fixed_inbound:
            removal_reasons[selection] = 'Fixed inbound'
            remaining_choices.remove(selection)
            continue

        if not is_location_allowed(selection, root, list(placed.values()) + ordered_pref, allNodes):
            removal_reasons[selection] ='Not allowed'
            remaining_choices.remove(selection)
            continue
        
        if not selection_links:
            # Terminal node
            if remaining_non_terminal_count - len(ordered_pref) > to_place:
                if open_branches < len(remaining_terminal) - 2:
                    removal_reasons[selection] = 'Open branches terminal'
                    remaining_choices.remove(selection)
                    continue
                elif remaining_non_terminal_count > open_branches:
                    removal_reasons[selection] = 'Open branches nonterminal'
                    remaining_choices.remove(selection)
                    continue

        if depth < 3 and len(placed) < 8 and selection == 'h_ac_AD0400':
            removal_reasons[selection] = 'Acad 400 not deep enough'
            remaining_choices.remove(selection)
            continue
        
        if depth < 4 and len(placed) < 12 and selection == 'h_gt_AD0200':
            removal_reasons[selection] = 'Augusta 200 not deep enough'
            remaining_choices.remove(selection)
            continue

        ordered_pref.append(selection)
        remaining_choices.remove(selection)
        new_remaining.remove(selection)
    
    # TODO: retain fixed links at start of list
    ordered_pref.sort(reverse=True, key= lambda x:
                      (len(gate_table[x]) if x in area_links else 0))

    if len(ordered_pref) < to_place:
        # logging.info(f"Unable to resolve sufficient allowed locations to be children of {root.name} at depth {depth}." + 
        #              f"placed {len(placed)}. Allowed {ordered_pref} but needed {to_place} (available {len(new_remaining)})")
        return (False, placed, remaining, openOrig)
    
    (rootX, rootY) = coords
    
    used_dirs = [5 - incoming_dir]
    usedUp = False
    usedDown = False
    usedRight = False
    usedLeft = False
    if incoming_dir == 4 or incoming_dir == 2:
        usedUp = True
    elif incoming_dir == 3 or incoming_dir == 1:
        usedDown = True
    elif incoming_dir == 5:
        usedRight = True
    elif incoming_dir == 0:
        usedLeft = True
    
    if rootX >= 18:
        usedRight = True
    if rootY < 4:
        usedUp = True
    if rootY > 8:
        usedDown = True
    if rootX < 2:
        usedLeft = True

    direction = -1

    while direction < 5:
        direction += 1
        true_dir = direction
        attempt_x = rootX
        attempt_y = rootY
        if true_dir == 5 - incoming_dir:
            continue
        if usedDown and (true_dir == 4 or true_dir == 2):
            continue
        if usedUp and (true_dir == 1 or true_dir == 3):
            continue
        if usedRight and true_dir == 0:
            continue
        if usedLeft and (true_dir == 5 or true_dir == 3):
            continue
        
        if true_dir == 0:
            attempt_x += 1
        elif true_dir == 1:
            attempt_y -= 1
        elif true_dir == 2:
            attempt_x += 1
            attempt_y += 1
        elif true_dir == 3:
            attempt_x -= 1
            attempt_y -= 1
        elif true_dir == 4:
            attempt_y += 1
        elif true_dir == 5:
            attempt_x -= 1
        
        if (attempt_x, attempt_y) in new_placement:
            continue

        active_child_area = ordered_pref[len(root.children)]
        active_child_coord = (attempt_x, attempt_y)
        activeChild = allNodes[active_child_area]

        if root.name == 'h_hp_AD0003' and activeChild.name == 'h_zz_NA0950':
            root.children.append(activeChild)
            # Bodhum 3x not a real location, so reuse the position
            new_placement[(rootX, rootY)] = activeChild.name
            activeChild.parent = root
            placementResult = try_place_children(activeChild, (rootX, rootY), new_placement,
                                              true_dir, depth + 1, new_remaining,
                                              allNodes, branch_factor, openOrig,
                                              dlc_enabled, random)
            if placementResult[0]:
                return placementResult
            else:
                activeChild.parent = None
                root.children.remove(activeChild)
                return placementResult
        
        possible_match = [n for n in new_placement.values() if n == activeChild.name]
        if possible_match:
            if activeChild.name == 'h_cs_NA0000' or activeChild.name == 'h_sp_NA0001':
                root.children.append(activeChild)
                activeChild.parent = root
                if len(root.children) == to_place:
                    break
                continue
            raise Exception('Node placed twice!')
        new_placement[active_child_coord] = activeChild.name
        root.children.append(activeChild)
        activeChild.parent = root
        placementResult = try_place_children(activeChild, active_child_coord, new_placement,
                                                                           true_dir, depth + 1, new_remaining,
                                                                           allNodes, branch_factor / to_place, open_branches,
                                                                           dlc_enabled, random)
        (success, added, remainingFromChild, nowOpen) = placementResult
        if not success:
            activeChild.parent = None
            del new_placement[active_child_coord]
            root.children.remove(activeChild)
        else:
            new_placement = added
            new_remaining = remainingFromChild
            open_branches = nowOpen
            used_dirs.append(true_dir)
            if len(root.children) == to_place:
                break
            if true_dir == 4 or true_dir == 2:
                usedDown = True
            elif true_dir == 3 or true_dir == 1:
                usedUp = True
            elif true_dir == 0:
                usedRight = True
            elif true_dir == 5:
                usedLeft = True
            direction = -1

    if len(root.children) < to_place:
        # logging.info(f"Unable to place children of {root.name} ({coords}). Placed {len(root.children)} of {to_place} at depth {depth}. placed {len(placed)} "+
        #              f"unwound {len(new_placement) - len(placed)}. Selected {ordered_pref} used directions {used_dirs}. "+
        #              f"{'up ' if usedUp else ''}{'down ' if usedDown else ''}{'elft ' if usedLeft else ''}{'right ' if usedRight else ''} "+
        #              f"used coords {new_placement.keys()}")
        #unlink children
        unlink_recursive(root)
        return (False, placed, remaining, openOrig)
    
    fixed = fixed_links.get(root.name, [])
    # Fixed links first, else order by outgoing gate count
    root.children.sort(reverse=True, key=lambda n:
        ((10 - fixed.index(n.name) if n.name in fixed else len(gate_table.get(n.name,[]))))
    )

    return (True, new_placement, new_remaining, open_branches)


def unlink_recursive(root: TreeNode):
    for child in root.children:
        unlink_recursive(child)
        child.parent = None
    root.children.clear()

# TODO: expose to options
forced_endgame = True

def is_location_allowed(location: str, parent: TreeNode, placed: list[str], nodes: dict[str,TreeNode]) -> bool:
    if forced_endgame:
        if (parent.name == 'h_zz_NA0950') != (location == 'h_ac_AD0500'):
            return False
        
    if location == 'h_sp_NA0001':
        for gate in ['h_sn_AD0300', 'h_gd_NA0000']:
            if gate in placed:
                rel_depth = resolve_node_depth_rel(nodes[gate], parent)
                if rel_depth < 0:
                    # logging.info(f"Location {location} cannot be placed as a child of {gate}")
                    return False

    if not gate_table.get(location, []):
        return True
    
    # pool filter option checks here

    return True

def resolve_node_depth_rel(root: TreeNode, node: TreeNode) -> int:
    depth = 0
    curr = node
    while curr != root:
        if not curr.parent:
            return -1
        curr = curr.parent
        depth += 1
    return depth

def weight_func(o: str, factor: float) -> int:
    g = 0
    if o in gate_table:
        links = len(gate_table[o])
        depthMod = 12 * factor
        if links == 1:
            g = (int)(links * depthMod)
        elif links > 1:
            g = (int)((3 - links) * depthMod)

    return g + 1

def select_weighted(list: list[str], factor: float, random: Random) -> str:
    total_weight = 0
    selected = None
    for item in list:
        weight = weight_func(item, factor)
        if weight < 0:
            raise Exception("Weight cannot be negative")
        if weight == 0:
            continue
        total_weight += weight
        if random.randint(0, total_weight) < weight:
            selected = item
    
    if total_weight == 0:
        raise Exception("Total weight cannot be 0")

    if not selected:
        # TODO: this is a hack. Should be something better?
        return list[0]

    return selected
