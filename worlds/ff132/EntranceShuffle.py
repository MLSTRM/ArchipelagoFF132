from typing import NamedTuple
from collections import defaultdict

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


def link_entrances(multiworld: MultiWorld, player: int, shuffle: bool):
    # Do some stuff
    start_loc = ""
    area_graph = generate_crux_graph() if shuffle else generate_vanilla_graph()
    
    for region_name, data in region_data_table.items():
            region = multiworld.get_region(region_name, player)
            if region_name in area_graph:
               region.add_exits(data.connecting_regions + [o.target_area for o in area_graph[region_name].links])
          #   elif region_name == 'Historia Crux':
          #      region.add_exits(['h_zz_NA0970', 'h_hm_AD0003'])
    # Once the graph is built, setup the entrance links
    # Also need to bake in the structure to the grid
    # for crux placement later on.
    # Finally an excuse to do crux "plando" for ease of import here
    return area_graph

def generate_entrance_rules(world: World, multiworld: MultiWorld, player: int, area_graph: dict[str, FF132AreaGraphNode]):
     # Set entrance rules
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
             links=[FF132AreaGraphLink('hs_bjaa01_gy','h_gy_AD0010'),
                    FF132AreaGraphLink('hs_bjaa02_zz','h_zz_NA0910'),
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
             links=[FF132AreaGraphLink('hs_hpaa95_hm', 'h_hm_AD0900'),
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

def generate_crux_graph():
    # Have to port across placement logic from c# here
    # opportunity to make it cleaner...
    # is this viable to autogen? probably not?
    raise Exception("Not yet supported!")