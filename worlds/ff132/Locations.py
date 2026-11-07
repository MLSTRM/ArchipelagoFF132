from typing import Dict, NamedTuple, Optional
from BaseClasses import Location, LocationProgressType


class FF132Location(Location):
    game: str = "Final Fantasy XIII-2"


class FF132LocationData(NamedTuple):
    region: str
    type: str
    str_id: str
    address: Optional[int] = None
    classification: LocationProgressType = LocationProgressType.DEFAULT
    fixed_item: Optional[str] = None


location_data_table: Dict[str, FF132LocationData] = {
    "Historia Crux - Initial Wild Artefacts": FF132LocationData(
        region="Historia Crux",
        address=1,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="ran_init_silver",
        fixed_item="opt_silver"
    ),
    "Historia Crux - Initial Shop Levels": FF132LocationData(
        region="Historia Crux",
        address=2,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="ran_init_shop",
        fixed_item="key_shop_level"
    ),
    "New Bodhum: 3AF - Winding Way South": FF132LocationData(
        region="h_hm_AD0003",
        address=3,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_001"
    ),
    "New Bodhum: 3AF - Winding Way West": FF132LocationData(
        region="h_hm_AD0003",
        address=4,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_002"
    ),
    "New Bodhum: 3AF - Winding Way North": FF132LocationData(
        region="h_hm_AD0003",
        address=5,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_003"
    ),
    "New Bodhum: 3AF - Winding Way Central": FF132LocationData(
        region="h_hm_AD0003",
        address=6,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_map"
    ),
    "New Bodhum: 3AF - Winding Way Final Island": FF132LocationData(
        region="h_hm_AD0003",
        address=7,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_006"
    ),
    "New Bodhum: 3AF - Winding Way Medicine Kit": FF132LocationData(
        region="h_hm_AD0003",
        address=8,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_024"
    ),
    "New Bodhum: 3AF - Tidal Shallows South": FF132LocationData(
        region="h_hm_AD0003",
        address=9,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_004"
    ),
    "New Bodhum: 3AF - Tidal Shallows North": FF132LocationData(
        region="h_hm_AD0003",
        address=10,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_005"
    ),
    "New Bodhum: 3AF - Meteorite Impact Site": FF132LocationData(
        region="h_hm_AD0003",
        address=11,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_007"
    ),
    "New Bodhum: 3AF - Tidal Shallows Graviton Fragment": FF132LocationData(
        region="h_hm_AD0003",
        address=12,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn1"
    ),
    "New Bodhum: 3AF - Gogmagog Alpha Fragment": FF132LocationData(
        region="h_hm_AD0003",
        address=13,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_hmaa001"
    ),
    "New Bodhum: 3AF - Gogmagog Beta Fragment": FF132LocationData(
        region="h_hm_AD0003",
        address=14,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_hmaa002"
    ),
    "New Bodhum: 3AF - Snow's Necklace {Live Trigger}": FF132LocationData(
        region="h_hm_AD0003",
        address=15,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_s_neck"
    ),
    "New Bodhum: 3AF - Lightning's Knife": FF132LocationData(
        region="h_hm_AD0003",
        address=16,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_l_knife"
    ),
    "New Bodhum: 3AF - Giant's Artefact": FF132LocationData(
        region="h_hm_AD0003",
        address=17,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_hmaa01_bj"
    ),
    "New Bodhum: 3AF - Meteorite Impact Site Fragment (1)": FF132LocationData(
        region="h_hp_AD0003",
        address=18,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_hpaa_001"
    ),
    "New Bodhum: 3AF - Meteorite Impact Site Fragment (2)": FF132LocationData(
        region="h_hp_AD0003",
        address=19,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_hpaa_002"
    ),
    "New Bodhum: 700AF - Unlock Improved Moogle Hunt": FF132LocationData(
        region="h_hm_AD0700",
        address=20,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zmog_level_3"
    ),
    "New Bodhum: 700AF - Beachfront Northeast": FF132LocationData(
        region="h_hm_AD0700",
        address=21,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_015"
    ),
    "New Bodhum: 700AF - Town Square East": FF132LocationData(
        region="h_hm_AD0700",
        address=22,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmha_map"
    ),
    "New Bodhum: 700AF - Town Square Central": FF132LocationData(
        region="h_hm_AD0700",
        address=23,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmha_001"
    ),
    "New Bodhum: 700AF - Beachfront Start Area": FF132LocationData(
        region="h_hm_AD0700",
        address=24,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmha_002"
    ),
    "New Bodhum: 700AF - Town Square Fragment West": FF132LocationData(
        region="h_hm_AD0700",
        address=25,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmha_003"
    ),
    "New Bodhum: 700AF - Artefact of the Ark": FF132LocationData(
        region="h_hm_AD0700",
        address=26,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmha_opt01"
    ),
    "New Bodhum: 700AF - Hope's Message": FF132LocationData(
        region="h_hm_AD0700",
        address=27,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_hmha001"
    ),
    "New Bodhum: 700AF - Noel's Message": FF132LocationData(
        region="h_hm_AD0700",
        address=28,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_hmha002"
    ),
    "New Bodhum: 700AF - Serah's Message": FF132LocationData(
        region="h_hm_AD0700",
        address=29,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_hmha003"
    ),
    "Bresha Ruins: 5AF - Unlock Moogle Hunt": FF132LocationData(
        region="h_bj_AD0005",
        address=30,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zmog_level_1"
    ),
    "Bresha Ruins: 5AF - Excavation Site Southeast": FF132LocationData(
        region="h_bj_AD0005",
        address=31,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_001"
    ),
    "Bresha Ruins: 5AF - Excavation Site Near Chocolina": FF132LocationData(
        region="h_bj_AD0005",
        address=32,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_003"
    ),
    "Bresha Ruins: 5AF - Excavation Site North Reveal": FF132LocationData(
        region="h_bj_AD0005",
        address=33,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_012"
    ),
    "Bresha Ruins: 5AF - Excavation Site Stairs East": FF132LocationData(
        region="h_bj_AD0005",
        address=34,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_024"
    ),
    "Bresha Ruins: 5AF - Excavation Site Tent Reveal": FF132LocationData(
        region="h_bj_AD0005",
        address=35,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_026"
    ),
    "Bresha Ruins: 5AF - Excavation Site Central Throw Chest": FF132LocationData(
        region="h_bj_AD0005",
        address=36,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_008"
    ),
    "Bresha Ruins: 5AF - Excavation Site West Tunnel": FF132LocationData(
        region="h_bj_AD0005",
        address=37,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_014"
    ),
    "Bresha Ruins: 5AF - Excavation Site Stairs West": FF132LocationData(
        region="h_bj_AD0005",
        address=38,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_hmaa_reopt"
    ),
    "Bresha Ruins: 5AF - Echoes of the Past Southeast": FF132LocationData(
        region="h_bj_AD0005",
        address=39,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_023"
    ),
    "Bresha Ruins: 5AF - Echoes of the Past Locked Inside West": FF132LocationData(
        region="h_bj_AD0005",
        address=40,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_010"
    ),
    "Bresha Ruins: 5AF - Echoes of the Past Locked Inside East": FF132LocationData(
        region="h_bj_AD0005",
        address=41,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_019"
    ),
    "Bresha Ruins: 5AF - Echoes of the Past Locked Inside North Reveal": FF132LocationData(
        region="h_bj_AD0005",
        address=42,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_021"
    ),
    "Bresha Ruins: 5AF - Echoes of the Past Wild Artefact Reveal": FF132LocationData(
        region="h_bj_AD0005",
        address=43,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_opts1"
    ),
    "Bresha Ruins: 5AF - Eclipse Artefact": FF132LocationData(
        region="h_bj_AD0005",
        address=44,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_opt01"
    ),
    "Bresha Ruins: 5AF - Reunion Artefact": FF132LocationData(
        region="h_bj_AD0005",
        address=45,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_opt02"
    ),
    "Bresha Ruins: 5AF - Echoes of the Past Chocobo jump area Fragment Reveal": FF132LocationData(
        region="h_bj_AD0005",
        address=46,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn2"
    ),
    "Bresha Ruins: 5AF - Academy Communicator": FF132LocationData(
        region="h_bj_AD0005",
        address=47,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_acdmycom"
    ),
    "Bresha Ruins: 5AF - Map of the Bresha Ruins": FF132LocationData(
        region="h_bj_AD0005",
        address=48,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_bj"
    ),
    "Bresha Ruins: 5AF - Delicate Crystal": FF132LocationData(
        region="h_bj_AD0005",
        address=49,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_bjaa001"
    ),
    "Bresha Ruins: 5AF - Atlas Fragment": FF132LocationData(
        region="h_bj_AD0005",
        address=50,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_bjaa001"
    ),
    "Bresha Ruins: 100AF - Echoes of the Past East Advanced Reveal": FF132LocationData(
        region="h_bj_AD0100",
        address=51,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_006"
    ),
    "Bresha Ruins: 100AF - Echoes of the Past East": FF132LocationData(
        region="h_bj_AD0100",
        address=52,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_016"
    ),
    "Bresha Ruins: 100AF - Echoes of the Past North Inside central Advanced Reveal": FF132LocationData(
        region="h_bj_AD0100",
        address=53,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjba_001"
    ),
    "Bresha Ruins: 100AF - Echoes of the Past Near control panel Advanced Reveal": FF132LocationData(
        region="h_bj_AD0100",
        address=54,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjba_reopt"
    ),
    "Bresha Ruins: 100AF - Echoes of the Past Pillar area": FF132LocationData(
        region="h_bj_AD0100",
        address=55,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_csza_reopt"
    ),
    "Bresha Ruins: 100AF - Toilet Paper Coupon": FF132LocationData(
        region="h_bj_AD0100",
        address=56,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_tissue"
    ),
    "Bresha Ruins: 100AF - Monster Analysis Report": FF132LocationData(
        region="h_bj_AD0100",
        address=57,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_mon_data"
    ),
    "Bresha Ruins: 300AF - Echoes of the Past Wild gate area": FF132LocationData(
        region="h_bj_AD0300",
        address=58,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_025"
    ),
    "Bresha Ruins: 300AF - Echoes of the Past Recording Device": FF132LocationData(
        region="h_bj_AD0300",
        address=59,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjda_001"
    ),
    "Bresha Ruins: 300AF - Echoes of the Past Chocobo jump area": FF132LocationData(
        region="h_bj_AD0300",
        address=60,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjda_reopt"
    ),
    "Bresha Ruins: 300AF - Lamentable Rest Wild Artefact": FF132LocationData(
        region="h_bj_AD0300",
        address=61,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjda_opts1"
    ),
    "Bresha Ruins: 300AF - Old Device": FF132LocationData(
        region="h_bj_AD0300",
        address=62,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zkey_kansoku"
    ),
    "Bresha Ruins: 300AF - Commander's Report": FF132LocationData(
        region="h_bj_AD0300",
        address=63,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_f_colonel"
    ),
    "Bresha Ruins: 300AF - My Buddy's Message": FF132LocationData(
        region="h_bj_AD0300",
        address=64,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zkey_f_message"
    ),
    "Bresha Ruins: 300AF - Silver Petal": FF132LocationData(
        region="h_bj_AD0300",
        address=65,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_yukimi"
    ),
    "Bresha Ruins: 5AF/300AF - Echoes of the Past Chocobo Jump area": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0300",
        address=66,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_005"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past Outside North Slope": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=67,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_002"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past Inside Northwest Reveal": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=68,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_004"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past Outside Northeast": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=69,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_013"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past Outside Reveal near tunnel": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=70,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_015"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past South Inside East": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=71,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_017"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past South Inside Lower": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=72,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_018"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past North Inside Central": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=73,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_020"
    ),
    "Bresha Ruins: 5AF/300AF/100AF - Echoes of the Past South Inside West Reveal": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=74,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_022"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Raised area box": FF132LocationData(
        region="h_gy_AD0010",
        address=75,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_012"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Central alcove box": FF132LocationData(
        region="h_gy_AD0010",
        address=76,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_025"
    ),
    "Yaschas Massif: 10AF - Hollow Artefact": FF132LocationData(
        region="h_gy_AD0010",
        address=77,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_gyaa01_gw"
    ),
    "Yaschas Massif: 10AF - Map of the Yaschas Massif": FF132LocationData(
        region="h_gy_AD0010",
        address=78,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_gy"
    ),
    "Yaschas Massif: 10AF - Behemoth Fang": FF132LocationData(
        region="h_gy_AD0010",
        address=79,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_behi_fang"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Box near shop": FF132LocationData(
        region="h_gy_AD0010",
        address=80,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_bjaa_reopt"
    ),
    "Yaschas Massif: 10AF - Aloeidai Fragment": FF132LocationData(
        region="h_gy_AD0010",
        address=81,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gyaa003"
    ),
    "Yaschas Massif: 10AF - Paddreaean Archaeopolis Statue Fragment": FF132LocationData(
        region="h_gy_AD0010",
        address=82,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_013"
    ),
    "Yaschas Massif: 1XAF - Pass of Paddra Southeast corridor": FF132LocationData(
        region="h_gh_AD0010",
        address=83,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_026"
    ),
    "Yaschas Massif: 1XAF - Pass of Paddra Near South Gate": FF132LocationData(
        region="h_gh_AD0010",
        address=84,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_027"
    ),
    "Yaschas Massif: 1XAF - Pass of Paddra Inside hole": FF132LocationData(
        region="h_gh_AD0010",
        address=85,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_028"
    ),
    "Yaschas Massif: 1XAF - Pass of Paddra Big Jumps": FF132LocationData(
        region="h_gh_AD0010",
        address=86,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_reopt"
    ),
    "Yaschas Massif: 1XAF - Paddreaean Archaeopolis Plaza Southwest": FF132LocationData(
        region="h_gh_AD0010",
        address=87,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_007"
    ),
    "Yaschas Massif: 100AF - Pass of Paddra Northeast corridor": FF132LocationData(
        region="h_gy_AD0100",
        address=88,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_010"
    ),
    "Yaschas Massif: 100AF - Pass of Paddra Near Shop": FF132LocationData(
        region="h_gy_AD0100",
        address=89,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_019"
    ),
    "Yaschas Massif: 100AF - Pass of Paddra East lower area": FF132LocationData(
        region="h_gy_AD0100",
        address=90,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_020"
    ),
    "Yaschas Massif: 100AF - Paddreaean Archaeopolis Tent box": FF132LocationData(
        region="h_gy_AD0100",
        address=91,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_021"
    ),
    "Yaschas Massif: 100AF - Paddreaean Archaeopolis Behind statue fence": FF132LocationData(
        region="h_gy_AD0100",
        address=92,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_022"
    ),
    "Yaschas Massif: 100AF - Paddreaean Archaeopolis Below slope out": FF132LocationData(
        region="h_gy_AD0100",
        address=93,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyba_reopt"
    ),
    "Yaschas Massif: 100AF - Pass of Paddra Fragment Near Hole": FF132LocationData(
        region="h_gy_AD0100",
        address=94,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn5"
    ),
    "Yaschas Massif: 100AF - Paddreaean Archaeopolis Clear Rift": FF132LocationData(
        region="h_gy_AD0100",
        address=95,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyba_opts1"
    ),
    "Yaschas Massif: 100AF - Thorne's Information": FF132LocationData(
        region="h_gy_AD0100",
        address=96,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_sone_info"
    ),
    "Yaschas Massif: 110AF - Pass of Paddra East of central hole": FF132LocationData(
        region="h_gy_AD0200",
        address=97,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_018"
    ),
    "Yaschas Massif: 110AF - Pass of Paddra Throw North": FF132LocationData(
        region="h_gy_AD0200",
        address=98,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_024"
    ),
    "Yaschas Massif: 110AF - Paddreaean Archaeopolis Tent Reveal": FF132LocationData(
        region="h_gy_AD0200",
        address=99,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_023"
    ),
    "Yaschas Massif: 110AF - Paddreaean Archaeopolis Statue Slope West": FF132LocationData(
        region="h_gy_AD0200",
        address=100,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyca_reopt"
    ),
    "Yaschas Massif: 110AF - Wedding Jewelry": FF132LocationData(
        region="h_gy_AD0200",
        address=101,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_y_baggage"
    ),
    "Yaschas Massif: 110AF - Technician's Note": FF132LocationData(
        region="h_gy_AD0200",
        address=102,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_f_proof"
    ),
    "Yaschas Massif: 1XAF/110AF/100AF - Paddreaean Archaeopolis Upper South Balcony": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=103,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_016"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Southwest reveal": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=104,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_001"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Southeast throw": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=105,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_002"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Northwest alcove": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=106,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_003"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Raised area": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=107,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_004"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra West alcove": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=108,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_006"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Northeast junction reveal": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=109,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_008"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra East alcove": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=110,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_009"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Southwest": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=111,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_029"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra Below raised area": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=112,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_031"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Pass of Paddra North junction": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=113,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_032"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Paddreaean Archaeopolis Upper Statue": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=114,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_005"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Paddreaean Archaeopolis Lower alcove": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=115,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_011"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Paddreaean Archaeopolis Statue slopes": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=116,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_014"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Paddreaean Archaeopolis Plaza Southeast": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=117,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_015"
    ),
    "Yaschas Massif: 10AF/1XAF/110AF/100AF - Paddreaean Archaeopolis Plaza Northeast": FF132LocationData(
        region="h_gh_AD0010|h_gy_AD0010|h_gy_AD0100|h_gy_AD0200",
        address=118,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_030"
    ),
    "Oerba: 200AF - Village Proper Fragment On top of building": FF132LocationData(
        region="h_gw_AD0200",
        address=119,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn3"
    ),
    "Oerba: 200AF - The Ashensand Fragment Near Entry": FF132LocationData(
        region="h_gw_AD0200",
        address=120,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_024"
    ),
    "Oerba: 200AF - Village Proper Wild Artefact West Throw": FF132LocationData(
        region="h_gw_AD0200",
        address=121,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_opt01"
    ),
    "Oerba: 200AF - Village Proper Bhakti's House": FF132LocationData(
        region="h_gw_AD0200",
        address=122,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gyaa_reopt"
    ),
    "Oerba: 200AF - Artefact of Origins": FF132LocationData(
        region="h_gw_AD0200",
        address=123,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_gwca01_gh"
    ),
    "Oerba: 200AF - Time's Stardust": FF132LocationData(
        region="h_gw_AD0200",
        address=124,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca001"
    ),
    "Oerba: 200AF - Time's Shell": FF132LocationData(
        region="h_gw_AD0200",
        address=125,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca002"
    ),
    "Oerba: 200AF - Time's Coral": FF132LocationData(
        region="h_gw_AD0200",
        address=126,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca003"
    ),
    "Oerba: 300AF - Village Proper West Throw": FF132LocationData(
        region="h_gw_AD0300",
        address=127,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_reopt"
    ),
    "Oerba: 300AF - Village Proper Central Throw": FF132LocationData(
        region="h_gw_AD0300",
        address=128,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwda_reopt"
    ),
    "Oerba: 300AF - Village Proper West Rift (1)": FF132LocationData(
        region="h_gw_AD0300",
        address=129,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca004"
    ),
    "Oerba: 300AF - Village Proper Southeast Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=130,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca005"
    ),
    "Oerba: 300AF - Village Proper Northeast Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=131,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca006"
    ),
    "Oerba: 300AF - Village Proper Billboard Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=132,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca007"
    ),
    "Oerba: 300AF - Village Proper Northwest Hidden Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=133,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca008"
    ),
    "Oerba: 300AF - Ashensand Hidden Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=134,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca009"
    ),
    "Oerba: 300AF - Village Proper Gate Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=135,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca010"
    ),
    "Oerba: 300AF - Village Proper Near Tree Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=136,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca011"
    ),
    "Oerba: 300AF - Village Entrance Rift": FF132LocationData(
        region="h_gw_AD0300",
        address=137,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca012"
    ),
    "Oerba: 400AF - Village Proper Branches Throw near beach": FF132LocationData(
        region="h_gw_AD0400",
        address=138,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwea_reopt"
    ),
    "Oerba: 400AF - The Ashensand Far east shore": FF132LocationData(
        region="h_gw_AD0400",
        address=139,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_007"
    ),
    "Oerba: 400AF - The Ashensand East Shoreline": FF132LocationData(
        region="h_gw_AD0400",
        address=140,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_011"
    ),
    "Oerba: 400AF - The Ashensand Village entrance": FF132LocationData(
        region="h_gw_AD0400",
        address=141,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_012"
    ),
    "Oerba: 400AF - The Ashensand Fragment West Shoreline": FF132LocationData(
        region="h_gw_AD0400",
        address=142,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn6"
    ),
    "Oerba: 400AF - Village Proper Central Rift": FF132LocationData(
        region="h_gw_AD0400",
        address=143,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca013"
    ),
    "Oerba: 400AF - Village Proper South Rift": FF132LocationData(
        region="h_gw_AD0400",
        address=144,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca014"
    ),
    "Oerba: 400AF - Ashensand Shoreline Rift": FF132LocationData(
        region="h_gw_AD0400",
        address=145,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca015"
    ),
    "Oerba: 400AF - Village Proper North Rift": FF132LocationData(
        region="h_gw_AD0400",
        address=146,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca016"
    ),
    "Oerba: 400AF - Village Proper West Rift (2)": FF132LocationData(
        region="h_gw_AD0400",
        address=147,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca017"
    ),
    "Oerba: 400AF - Deserted Schoolhouse Hiden Rift": FF132LocationData(
        region="h_gw_AD0400",
        address=148,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca018"
    ),
    "Oerba: 400AF - Village Proper Hidden Rift in building": FF132LocationData(
        region="h_gw_AD0400",
        address=149,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca019"
    ),
    "Oerba: 400AF - Ashensand Rift near stairs": FF132LocationData(
        region="h_gw_AD0400",
        address=150,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgpzl_gwca020"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper West Alcove": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=151,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_001"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper Behind Central Building": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=152,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_002"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper Between trees": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=153,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_003"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper Raise area south of beach stairs": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=154,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_004"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper West of beach stairs": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=155,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_008"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper Main road": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=156,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_010"
    ),
    "Oerba: 200AF/300AF/400AF - Village Proper Inside East building": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=157,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_map"
    ),
    "Oerba: 200AF/300AF/400AF - Deserted Schoolhouse Drop down": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=158,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_006"
    ),
    "Oerba: 200AF/300AF/400AF - Deserted Schoolhouse Entry": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=159,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_009"
    ),
    "Oerba: 200AF/300AF/400AF - The Ashensand On stairs": FF132LocationData(
        region="h_gw_AD0200|h_gw_AD0300|h_gw_AD0400",
        address=160,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gwca_005"
    ),
    "Sunleth Waterscape: 300AF - Unlock Moogle Throw": FF132LocationData(
        region="h_sn_AD0300",
        address=161,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zmog_level_2"
    ),
    "Sunleth Waterscape: 300AF - Overgrown Forest Fragment Lower": FF132LocationData(
        region="h_sn_AD0300",
        address=162,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_016"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail Wild Artefact South east throw": FF132LocationData(
        region="h_sn_AD0300",
        address=163,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_opts1"
    ),
    "Sunleth Waterscape: 300AF - Map of the Sunleth Waterscape": FF132LocationData(
        region="h_sn_AD0300",
        address=164,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_sn"
    ),
    "Sunleth Waterscape: 300AF - Combat Artefact": FF132LocationData(
        region="h_sn_AD0300",
        address=165,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_snda01_cl"
    ),
    "Sunleth Waterscape: 300AF - Thundering Artefact": FF132LocationData(
        region="h_sn_AD0300",
        address=166,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_snda02_gd"
    ),
    "Sunleth Waterscape: 300AF - Mutantomato Fragment": FF132LocationData(
        region="h_sn_AD0300",
        address=167,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snda002"
    ),
    "Sunleth Waterscape: 400AF - Assembly Area Minflans": FF132LocationData(
        region="h_sn_AD0400",
        address=168,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snea_reopt"
    ),
    "Sunleth Waterscape: 400AF - Assembly Area Graviton Core": FF132LocationData(
        region="h_sn_AD0400",
        address=169,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn7"
    ),
    "Sunleth Waterscape: 400AF - Lapis Lazuli": FF132LocationData(
        region="h_sn_AD0400",
        address=170,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snea001"
    ),
    "Sunleth Waterscape: 400AF - Heliodor Ore": FF132LocationData(
        region="h_sn_AD0400",
        address=171,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snea002"
    ),
    "Sunleth Waterscape: 400AF - Carnelian": FF132LocationData(
        region="h_sn_AD0400",
        address=172,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snea003"
    ),
    "Sunleth Waterscape: 400AF - Celestine": FF132LocationData(
        region="h_sn_AD0400",
        address=173,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snea004"
    ),
    "Sunleth Waterscape: 400AF - Cosmo Aura": FF132LocationData(
        region="h_sn_AD0400",
        address=174,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snea005"
    ),
    "Sunleth Waterscape: 400AF - Miniflan Fragment": FF132LocationData(
        region="h_sn_AD0400",
        address=175,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_snea006"
    ),
    "Sunleth Waterscape: 300AF/400AF - Base of the Crystal North": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=176,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_010"
    ),
    "Sunleth Waterscape: 300AF/400AF - Animal Trail West throw south": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=177,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_001"
    ),
    "Sunleth Waterscape: 300AF/400AF - Animal Trail West throw north": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=178,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_002"
    ),
    "Sunleth Waterscape: 300AF/400AF - Animal Trail Northeast throw": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=179,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_017"
    ),
    "Sunleth Waterscape: 300AF/400AF - Animal Trail East throw": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=180,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_018"
    ),
    "Sunleth Waterscape: 300AF/400AF - Warpwood": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=181,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_019"
    ),
    "Sunleth Waterscape: 300AF/400AF - Hidden Woodland Area North": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=182,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_012"
    ),
    "Sunleth Waterscape: 300AF/400AF - Hidden Woodland Area South": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=183,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_015"
    ),
    "Sunleth Waterscape: 300AF/400AF - Bow Isle": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=184,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_020"
    ),
    "Sunleth Waterscape: 300AF/400AF - Isle of Arboreal Embrace South throw": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=185,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_011"
    ),
    "Sunleth Waterscape: 300AF/400AF - Lush Woodland Path North path": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=186,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_013"
    ),
    "Sunleth Waterscape: 300AF/400AF - Overgrown Forest South jumps": FF132LocationData(
        region="h_sn_AD0300|h_sn_AD0400",
        address=187,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_009"
    ),
    "Coliseum: ???AF - Coliseum 12pm": FF132LocationData(
        region="h_cl_NA0000",
        address=188,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_clza_001"
    ),
    "Coliseum: ???AF - Coliseum 11pm": FF132LocationData(
        region="h_cl_NA0000",
        address=189,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_clza_002"
    ),
    "Coliseum: ???AF - Coliseum 2pm": FF132LocationData(
        region="h_cl_NA0000",
        address=190,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_clza_003"
    ),
    "Coliseum: ???AF - Coliseum 10pm": FF132LocationData(
        region="h_cl_NA0000",
        address=191,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_clza_004"
    ),
    "Coliseum: ???AF - Coliseum 8pm": FF132LocationData(
        region="h_cl_NA0000",
        address=192,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_clza_005"
    ),
    "Coliseum: ???AF - Coliseum Ramp": FF132LocationData(
        region="h_cl_NA0000",
        address=193,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_clza_map"
    ),
    "Coliseum: ???AF - White Hole Gem": FF132LocationData(
        region="h_cl_NA0000",
        address=194,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_clza001"
    ),
    "Archylte Steppe: ???AF - Nomad Camp Under building": FF132LocationData(
        region="h_gd_NA0000",
        address=195,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_001"
    ),
    "Archylte Steppe: ???AF - Nomad Camp Balcony": FF132LocationData(
        region="h_gd_NA0000",
        address=196,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_018"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Below weather machine": FF132LocationData(
        region="h_gd_NA0000",
        address=197,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_002"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity West in gorge": FF132LocationData(
        region="h_gd_NA0000",
        address=198,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_003"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Next to rock": FF132LocationData(
        region="h_gd_NA0000",
        address=199,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_016"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Near west gate": FF132LocationData(
        region="h_gd_NA0000",
        address=200,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_017"
    ),
    "Archylte Steppe: ???AF - Stonestump Wastelands South of gorge": FF132LocationData(
        region="h_gd_NA0000",
        address=201,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_006"
    ),
    "Archylte Steppe: ???AF - Stonestump Wastelands Under bridge southwest": FF132LocationData(
        region="h_gd_NA0000",
        address=202,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_009"
    ),
    "Archylte Steppe: ???AF - Stonestump Wastelands Southwest edge throw": FF132LocationData(
        region="h_gd_NA0000",
        address=203,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_012"
    ),
    "Archylte Steppe: ???AF - Stonestump Wastelands Near marsh throw": FF132LocationData(
        region="h_gd_NA0000",
        address=204,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_014"
    ),
    "Archylte Steppe: ???AF - Sanctorium Southeast": FF132LocationData(
        region="h_gd_NA0000",
        address=205,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_011"
    ),
    "Archylte Steppe: ???AF - Grave Ridge Top of Alcove": FF132LocationData(
        region="h_gd_NA0000",
        address=206,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_004"
    ),
    "Archylte Steppe: ???AF - Grave Ridge Alcove reveal": FF132LocationData(
        region="h_gd_NA0000",
        address=207,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_007"
    ),
    "Archylte Steppe: ???AF - Grave Ridge Southeast": FF132LocationData(
        region="h_gd_NA0000",
        address=208,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_008"
    ),
    "Archylte Steppe: ???AF - Grave Ridge On pillar": FF132LocationData(
        region="h_gd_NA0000",
        address=209,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_013"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes North alcove": FF132LocationData(
        region="h_gd_NA0000",
        address=210,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_010"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes Central": FF132LocationData(
        region="h_gd_NA0000",
        address=211,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_005"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes West": FF132LocationData(
        region="h_gd_NA0000",
        address=212,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_019"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes Wild Artefact Northwest ledge below": FF132LocationData(
        region="h_gd_NA0000",
        address=213,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gdza_opts1"
    ),
    "Archylte Steppe: ???AF - Crimson Crystal": FF132LocationData(
        region="h_gd_NA0000",
        address=214,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gdza003"
    ),
    "Archylte Steppe: ???AF - Azure Crystal": FF132LocationData(
        region="h_gd_NA0000",
        address=215,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gdza004"
    ),
    "Archylte Steppe: ???AF - Forest Crystal": FF132LocationData(
        region="h_gd_NA0000",
        address=216,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gdza005"
    ),
    "Archylte Steppe: ???AF - Amber Crystal": FF132LocationData(
        region="h_gd_NA0000",
        address=217,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gdza006"
    ),
    "Archylte Steppe: ???AF - Violet Crystal": FF132LocationData(
        region="h_gd_NA0000",
        address=218,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gdza007"
    ),
    "Archylte Steppe: ???AF - Rough Wool": FF132LocationData(
        region="h_gd_NA0000",
        address=219,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_gowa_wool"
    ),
    "Archylte Steppe: ???AF - Thick Wool": FF132LocationData(
        region="h_gd_NA0000",
        address=220,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_nuku_wool"
    ),
    "Archylte Steppe: ???AF - Fluffy Wool": FF132LocationData(
        region="h_gd_NA0000",
        address=221,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_moko_wool"
    ),
    "Archylte Steppe: ???AF - Map of the Steppe": FF132LocationData(
        region="h_gd_NA0000",
        address=222,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_gd"
    ),
    "Academia: 400AF - Alley near shop": FF132LocationData(
        region="h_ac_AD0400",
        address=223,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_snda_reopt"
    ),
    "Academia: 400AF - New Town Graviton Core near Zenobia": FF132LocationData(
        region="h_ac_AD0400",
        address=224,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gvtn4"
    ),
    "Academia: 400AF - Tower Artefact": FF132LocationData(
        region="h_ac_AD0400",
        address=225,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_acea01_gt"
    ),
    "Academia: 400AF - Travel Guide: Bresha Ruins": FF132LocationData(
        region="h_ac_AD0400",
        address=226,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea001"
    ),
    "Academia: 400AF - Travel Guide: New Bodhum": FF132LocationData(
        region="h_ac_AD0400",
        address=227,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea002"
    ),
    "Academia: 400AF - Travel Guide: Yachas Massif": FF132LocationData(
        region="h_ac_AD0400",
        address=228,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea003"
    ),
    "Academia: 400AF - Travel Guide: Oerba": FF132LocationData(
        region="h_ac_AD0400",
        address=229,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea004"
    ),
    "Academia: 400AF - Travel Guide: Sunleth Waterscape": FF132LocationData(
        region="h_ac_AD0400",
        address=230,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea005"
    ),
    "Academia: 400AF - Travel Guide: Academia": FF132LocationData(
        region="h_ac_AD0400",
        address=231,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea006"
    ),
    "Academia: 400AF - Travel Guide: Augusta Tower": FF132LocationData(
        region="h_ac_AD0400",
        address=232,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea007"
    ),
    "Academia: 400AF - Travel Guide: Vile Peaks": FF132LocationData(
        region="h_ac_AD0400",
        address=233,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea008"
    ),
    "Academia: 400AF - Travel Guide: Archylte Steppe": FF132LocationData(
        region="h_ac_AD0400",
        address=234,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea009"
    ),
    "Academia: 400AF - Travel Guide: A Dying World": FF132LocationData(
        region="h_ac_AD0400",
        address=235,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea010"
    ),
    "Academia: 400AF - Academic Rank: Paradox Professor": FF132LocationData(
        region="h_ac_AD0400",
        address=236,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea011"
    ),
    "Academia: 400AF - Zenobia Fragment": FF132LocationData(
        region="h_ac_AD0400",
        address=237,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acea012"
    ),
    "Academia: 4XXAF - Central Bridge West of Academy entrance": FF132LocationData(
        region="h_aa_AD0400",
        address=238,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_015"
    ),
    "Academia: 4XXAF - Entrance inside desk": FF132LocationData(
        region="h_aa_AD0400",
        address=239,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_reopt"
    ),
    "Academia: 4XXAF - Research Facility Lower": FF132LocationData(
        region="h_aa_AD0400",
        address=240,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_011"
    ),
    "Academia: 4XXAF - Grand Avenue Lower Alcove": FF132LocationData(
        region="h_aa_AD0400",
        address=241,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_009"
    ),
    "Academia: 4XXAF - Grand Avenue Near shop": FF132LocationData(
        region="h_aa_AD0400",
        address=242,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_010"
    ),
    "Academia: 4XXAF - Alley Wild Artefact Southeast alcove": FF132LocationData(
        region="h_aa_AD0400",
        address=243,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_opts1"
    ),
    "Academia: 4XXAF - Brain Blast North Terminal (Entrance) Round 1": FF132LocationData(
        region="h_aa_AD0400",
        address=244,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_001"
    ),
    "Academia: 4XXAF - Brain Blast North Terminal (Entrance) Round 2": FF132LocationData(
        region="h_aa_AD0400",
        address=245,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_002"
    ),
    "Academia: 4XXAF - Brain Blast North Terminal (Entrance) Round 3": FF132LocationData(
        region="h_aa_AD0400",
        address=246,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_003"
    ),
    "Academia: 4XXAF - Brain Blast East Terminal (Grand Avenue) Round 1": FF132LocationData(
        region="h_aa_AD0400",
        address=247,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_004"
    ),
    "Academia: 4XXAF - Brain Blast East Terminal (Grand Avenue) Round 2": FF132LocationData(
        region="h_aa_AD0400",
        address=248,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_005"
    ),
    "Academia: 4XXAF - Brain Blast East Terminal (Grand Avenue) Round 3": FF132LocationData(
        region="h_aa_AD0400",
        address=249,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_006"
    ),
    "Academia: 4XXAF - Brain Blast Southwest Terminal (New Town) Round 1": FF132LocationData(
        region="h_aa_AD0400",
        address=250,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_007"
    ),
    "Academia: 4XXAF - Brain Blast Southwest Terminal (New Town) Round 2": FF132LocationData(
        region="h_aa_AD0400",
        address=251,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_008"
    ),
    "Academia: 4XXAF - Brain Blast Southwest Terminal (New Town) Round 3": FF132LocationData(
        region="h_aa_AD0400",
        address=252,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_009"
    ),
    "Academia: 4XXAF - Brain Blast Northwest Terminal (New Town) Round 1": FF132LocationData(
        region="h_aa_AD0400",
        address=253,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_010"
    ),
    "Academia: 4XXAF - Brain Blast Northwest Terminal (New Town) Round 2": FF132LocationData(
        region="h_aa_AD0400",
        address=254,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_011"
    ),
    "Academia: 4XXAF - Brain Blast Northwest Terminal (New Town) Round 3": FF132LocationData(
        region="h_aa_AD0400",
        address=255,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_012"
    ),
    "Academia: 4XXAF - Vagabond Artefact": FF132LocationData(
        region="h_aa_AD0400",
        address=256,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_aaea02_sp"
    ),
    "Academia: 400AF/4XXAF - Central Bridge East jump": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=257,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_005"
    ),
    "Academia: 400AF/4XXAF - Central Bridge Southwest": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=258,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_017"
    ),
    "Academia: 400AF/4XXAF - Alley Central": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=259,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_001"
    ),
    "Academia: 400AF/4XXAF - Alley Central Upper level": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=260,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_002"
    ),
    "Academia: 400AF/4XXAF - Alley Southeast": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=261,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_003"
    ),
    "Academia: 400AF/4XXAF - Alley East": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=262,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_012"
    ),
    "Academia: 400AF/4XXAF - Grand Avenue Raised walkway": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=263,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_004"
    ),
    "Academia: 400AF/4XXAF - Grand Avenue - Palace of Dreams": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=264,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_016"
    ),
    "Academia: 400AF/4XXAF - New Town North Alcove": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=265,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_006"
    ),
    "Academia: 400AF/4XXAF - New Town South Lower": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=266,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_007"
    ),
    "Academia: 400AF/4XXAF - New Town Northwest Lower": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=267,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_008"
    ),
    "Academia: 400AF/4XXAF - New Town West Upper": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=268,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_013"
    ),
    "Academia: 400AF/4XXAF - New Town North Upper": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=269,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acea_014"
    ),
    "Academia: 4XXAF/400AF - Map of Academia": FF132LocationData(
        region="h_aa_AD0400|h_ac_AD0400",
        address=270,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_ac"
    ),
    "Academia: 500AF - Academia 500 Initial Platform East": FF132LocationData(
        region="h_ac_AD0500",
        address=271,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_001"
    ),
    "Academia: 500AF - Academia 500 West static platform": FF132LocationData(
        region="h_ac_AD0500",
        address=272,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_002"
    ),
    "Academia: 500AF - Academia 500 East initial platform": FF132LocationData(
        region="h_ac_AD0500",
        address=273,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_003"
    ),
    "Academia: 500AF - Academia 500 First central platform": FF132LocationData(
        region="h_ac_AD0500",
        address=274,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_004"
    ),
    "Academia: 500AF - Academia 500 Second half west drop platform": FF132LocationData(
        region="h_ac_AD0500",
        address=275,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_005"
    ),
    "Academia: 500AF - Academia 500 Second half east drop platform": FF132LocationData(
        region="h_ac_AD0500",
        address=276,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_006"
    ),
    "Academia: 500AF - Academia 500 Second half west platform": FF132LocationData(
        region="h_ac_AD0500",
        address=277,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_007"
    ),
    "Academia: 500AF - Academia 500 Second half east platform": FF132LocationData(
        region="h_ac_AD0500",
        address=278,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_008"
    ),
    "Academia: 500AF - Academia 500 Second half middle platform": FF132LocationData(
        region="h_ac_AD0500",
        address=279,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_009"
    ),
    "Academia: 500AF - Academia 500 Above first central platform": FF132LocationData(
        region="h_ac_AD0500",
        address=280,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_map"
    ),
    "Academia: 500AF - Academia 500 Initial platform": FF132LocationData(
        region="h_ac_AD0500",
        address=281,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_reopt"
    ),
    "Academia: 500AF - Academia 500 Final platform": FF132LocationData(
        region="h_ac_AD0500",
        address=282,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_acfa_reopt"
    ),
    "Academia: 500AF - Academia 500 Second half central platform": FF132LocationData(
        region="h_ac_AD0500",
        address=283,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_spza_reopt"
    ),
    "Academia: 500AF - Amethyst and Luvulite Fragment": FF132LocationData(
        region="h_ac_AD0500",
        address=284,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_acfa001"
    ),
    "Augusta Tower: 200AF - 50th Floor Small Outer Ring Segment South": FF132LocationData(
        region="h_gt_AD0200",
        address=285,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_001"
    ),
    "Augusta Tower: 200AF - 50th Floor Small Outer Ring Segment West": FF132LocationData(
        region="h_gt_AD0200",
        address=286,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_002"
    ),
    "Augusta Tower: 200AF - 50th Floor East Inner Ring North": FF132LocationData(
        region="h_gt_AD0200",
        address=287,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_003"
    ),
    "Augusta Tower: 200AF - 50th Floor Large Outer Ring Segment West": FF132LocationData(
        region="h_gt_AD0200",
        address=288,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_004"
    ),
    "Augusta Tower: 200AF - 50th Floor Large Outer Ring Segment South": FF132LocationData(
        region="h_gt_AD0200",
        address=289,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_005"
    ),
    "Augusta Tower: 200AF - 50th Floor Southeast Room Ceiling": FF132LocationData(
        region="h_gt_AD0200",
        address=290,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_021"
    ),
    "Augusta Tower: 200AF - 50th Floor West Inner Ring Wild Artefact": FF132LocationData(
        region="h_gt_AD0200",
        address=291,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_opts1"
    ),
    "Augusta Tower: 200AF - 51st Floor Inner Ring South": FF132LocationData(
        region="h_gt_AD0200",
        address=292,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_006"
    ),
    "Augusta Tower: 200AF - 51st Floor Outer Ring West South Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=293,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_007"
    ),
    "Augusta Tower: 200AF - 51st Floor Outer Ring West Central Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=294,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_008"
    ),
    "Augusta Tower: 200AF - 51st Floor Inner Ring North": FF132LocationData(
        region="h_gt_AD0200",
        address=295,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_009"
    ),
    "Augusta Tower: 200AF - 51st Floor East Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=296,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_reopt"
    ),
    "Augusta Tower: 200AF - 52nd Floor Inner Ring East": FF132LocationData(
        region="h_gt_AD0200",
        address=297,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_010"
    ),
    "Augusta Tower: 200AF - 52nd Floor Middle Ring North": FF132LocationData(
        region="h_gt_AD0200",
        address=298,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_011"
    ),
    "Augusta Tower: 200AF - 52nd Floor Inner Ring West": FF132LocationData(
        region="h_gt_AD0200",
        address=299,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_012"
    ),
    "Augusta Tower: 200AF - 52nd Floor Outer Ring Northwest": FF132LocationData(
        region="h_gt_AD0200",
        address=300,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_013"
    ),
    "Augusta Tower: 200AF - 52nd Floor Outer Ring North Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=301,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_014"
    ),
    "Augusta Tower: 200AF - 52nd Floor Outer Ring East Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=302,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_015"
    ),
    "Augusta Tower: 200AF - 52nd Floor Middle Ring South": FF132LocationData(
        region="h_gt_AD0200",
        address=303,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_017"
    ),
    "Augusta Tower: 200AF - 52nd Floor Outer Ring South Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=304,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_020"
    ),
    "Augusta Tower: 200AF - Top Floor": FF132LocationData(
        region="h_gt_AD0200",
        address=305,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_016"
    ),
    "Augusta Tower: 200AF - 49th Floor Outer Ring East": FF132LocationData(
        region="h_gt_AD0200",
        address=306,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_018"
    ),
    "Augusta Tower: 200AF - 49th Floor Outer Ring West Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=307,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_022"
    ),
    "Augusta Tower: 200AF - 49th Floor Outer Ring Northeast Throw": FF132LocationData(
        region="h_gt_AD0200",
        address=308,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtca_023"
    ),
    "Augusta Tower: 200AF - Proto Fal'Cie Adam Fragment": FF132LocationData(
        region="h_gt_AD0200",
        address=309,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_gtca001"
    ),
    "Augusta Tower: 200AF - Artefact of Rebirth": FF132LocationData(
        region="h_gt_AD0200",
        address=310,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zopt_gtca01_aa"
    ),
    "Augusta Tower: 200AF - Access Key 13": FF132LocationData(
        region="h_gt_AD0200",
        address=311,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_access_13"
    ),
    "Augusta Tower: 200AF - Map of Augusta Tower": FF132LocationData(
        region="h_gt_AD0200",
        address=312,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_gt"
    ),
    "Augusta Tower: 300AF - 12th Floor Outer Ring East": FF132LocationData(
        region="h_gt_AD0300",
        address=313,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_001"
    ),
    "Augusta Tower: 300AF - 12th Floor Inner Ring North": FF132LocationData(
        region="h_gt_AD0300",
        address=314,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_002"
    ),
    "Augusta Tower: 300AF - 14th Floor West Room": FF132LocationData(
        region="h_gt_AD0300",
        address=315,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_003"
    ),
    "Augusta Tower: 300AF - 14th Floor Inner Ring South": FF132LocationData(
        region="h_gt_AD0300",
        address=316,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_004"
    ),
    "Augusta Tower: 300AF - 14th Floor Inner Ring North": FF132LocationData(
        region="h_gt_AD0300",
        address=317,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_005"
    ),
    "Augusta Tower: 300AF - 15th Floor Outer Ring South Throw": FF132LocationData(
        region="h_gt_AD0300",
        address=318,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_006"
    ),
    "Augusta Tower: 300AF - 15th Floor North Throw": FF132LocationData(
        region="h_gt_AD0300",
        address=319,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_007"
    ),
    "Augusta Tower: 300AF - 15th Floor Access Key 50": FF132LocationData(
        region="h_gt_AD0300",
        address=320,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkey_access_50"
    ),
    "Augusta Tower: 300AF - 13th Floor Southwest Throw": FF132LocationData(
        region="h_gt_AD0300",
        address=321,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_009"
    ),
    "Augusta Tower: 300AF - 13th Floor East Throw": FF132LocationData(
        region="h_gt_AD0300",
        address=322,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_010"
    ),
    "Augusta Tower: 300AF - 13th Floor Northwest": FF132LocationData(
        region="h_gt_AD0300",
        address=323,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_gtda_011"
    ),
    "Void Beyond - Throne of the Goddess Southwest": FF132LocationData(
        region="h_sp_NA0001|h_sp_NA0100",
        address=324,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_spza_001"
    ),
    "Void Beyond - Throne of the Goddess North Ledge": FF132LocationData(
        region="h_sp_NA0001|h_sp_NA0100",
        address=325,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_spza_002"
    ),
    "Void Beyond - Throne of the Goddess Southeast": FF132LocationData(
        region="h_sp_NA0001|h_sp_NA0100",
        address=326,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_spza_map"
    ),
    "Void Beyond - Throne of the Goddess South Throw": FF132LocationData(
        region="h_sp_NA0001|h_sp_NA0100",
        address=327,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_clza_reopt"
    ),
    "Void Beyond - Throne of the Goddess North Throw": FF132LocationData(
        region="h_sp_NA0001|h_sp_NA0100",
        address=328,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_gdza_reopt"
    ),
    "Void Beyond - Walk of Time Outer Ledge": FF132LocationData(
        region="h_sp_NA0001|h_sp_NA0100",
        address=329,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="tre_spza_005"
    ),
    "Void Beyond - Etro's Sorrow": FF132LocationData(
        region="h_sp_NA0100",
        address=330,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_spza001"
    ),
    "Void Beyond - Pulse's Resolution": FF132LocationData(
        region="h_sp_NA0100",
        address=331,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_spza002"
    ),
    "Void Beyond - Lindzei's Desire": FF132LocationData(
        region="h_sp_NA0100",
        address=332,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_spza003"
    ),
    "Void Beyond - Mwynn's Tenderness": FF132LocationData(
        region="h_sp_NA0100",
        address=333,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_spza004"
    ),
    "Void Beyond - Bhunivelze's Sleep": FF132LocationData(
        region="h_sp_NA0100",
        address=334,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_spza005"
    ),
    "Serendipity: ???AF - Map of Serendipity": FF132LocationData(
        region="h_cs_NA0000",
        address=335,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_cs"
    ),
    "Serendipity: ???AF - Casino Ticket": FF132LocationData(
        region="h_cs_NA0000",
        address=336,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zcs_chip_00"
    ),
    "Serendipity: ???AF - Temptation Plaza Outside": FF132LocationData(
        region="h_cs_NA0000",
        address=337,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_csza_002"
    ),
    "Serendipity: ???AF - Temptation Plaza Inside": FF132LocationData(
        region="h_cs_NA0000",
        address=338,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ghaa_reopt"
    ),
    "Serendipity: ???AF - Lucky Coin": FF132LocationData(
        region="h_cs_NA0000",
        address=339,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_csza001"
    ),
    "Serendipity: ???AF - Chocochick Down": FF132LocationData(
        region="h_cs_NA0000",
        address=340,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_csza003"
    ),
    "Serendipity: ???AF - Priceless Gift": FF132LocationData(
        region="h_cs_NA0000",
        address=341,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkeycasino_prz"
    ),
    "Serendipity: ???AF - Chaos Crystal": FF132LocationData(
        region="h_cs_NA0000",
        address=342,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkeychaos_cly"
    ),
    "Serendipity: ???AF - Setzer's Dice": FF132LocationData(
        region="h_cs_NA0000",
        address=343,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zkeycasino_dice"
    ),
    "Serendipity: ???AF - Mog's Manifestation": FF132LocationData(
        region="h_cs_NA0000",
        address=344,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege01"
    ),
    "Serendipity: ???AF - Bargain Hunter": FF132LocationData(
        region="h_cs_NA0000",
        address=345,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege02"
    ),
    "Serendipity: ???AF - Haggler": FF132LocationData(
        region="h_cs_NA0000",
        address=346,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege03"
    ),
    "Serendipity: ???AF - Chocobo Music (Cocoon)": FF132LocationData(
        region="h_cs_NA0000",
        address=347,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege04"
    ),
    "Serendipity: ???AF - Chocobo Music (Pulse)": FF132LocationData(
        region="h_cs_NA0000",
        address=348,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege20"
    ),
    "Serendipity: ???AF - Chocobo Music (Crazy)": FF132LocationData(
        region="h_cs_NA0000",
        address=349,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege21"
    ),
    "Serendipity: ???AF - Chocobo Music (Race)": FF132LocationData(
        region="h_cs_NA0000",
        address=350,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege22"
    ),
    "Serendipity: ???AF - Anti-grav Jump": FF132LocationData(
        region="h_cs_NA0000",
        address=351,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege05"
    ),
    "Serendipity: ???AF - Paradox Scope (Skill)": FF132LocationData(
        region="h_cs_NA0000",
        address=352,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege06"
    ),
    "Serendipity: ???AF - Rolling in CP": FF132LocationData(
        region="h_cs_NA0000",
        address=353,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege08"
    ),
    "Serendipity: ???AF - Mobile Mog": FF132LocationData(
        region="h_cs_NA0000",
        address=354,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege10"
    ),
    "Serendipity: ???AF - Monster Collector": FF132LocationData(
        region="h_cs_NA0000",
        address=355,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege11"
    ),
    "Serendipity: ???AF - Encounter Master (More)": FF132LocationData(
        region="h_cs_NA0000",
        address=356,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege12"
    ),
    "Serendipity: ???AF - Encounter Master (Less)": FF132LocationData(
        region="h_cs_NA0000",
        address=357,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege13"
    ),
    "Serendipity: ???AF - Battlemania": FF132LocationData(
        region="h_cs_NA0000",
        address=358,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege14"
    ),
    "Serendipity: ???AF - Field Killer": FF132LocationData(
        region="h_cs_NA0000",
        address=359,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege15"
    ),
    "Serendipity: ???AF - Eyes of the Goddess": FF132LocationData(
        region="h_cs_NA0000",
        address=360,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zprivilege18"
    ),
    "A Dying World: 700AF - Abyssal Fissure Northwest": FF132LocationData(
        region="h_dd_AD0700",
        address=361,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_008"
    ),
    "A Dying World: 700AF - Abyssal Fissure Southwest debris": FF132LocationData(
        region="h_dd_AD0700",
        address=362,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_011"
    ),
    "A Dying World: 700AF - Abyssal Fissure West Alcove": FF132LocationData(
        region="h_dd_AD0700",
        address=363,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_013"
    ),
    "A Dying World: 700AF - The Black Sands Southwest": FF132LocationData(
        region="h_dd_AD0700",
        address=364,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_010"
    ),
    "A Dying World: 700AF - The Black Sands Near Shop": FF132LocationData(
        region="h_dd_AD0700",
        address=365,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_015"
    ),
    "A Dying World: 700AF - The Dead Sands West Alcove": FF132LocationData(
        region="h_dd_AD0700",
        address=366,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_007"
    ),
    "A Dying World: 700AF - The Dead Sands Central": FF132LocationData(
        region="h_dd_AD0700",
        address=367,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_014"
    ),
    "A Dying World: 700AF - The Dead Sands Southwest": FF132LocationData(
        region="h_dd_AD0700",
        address=368,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_016"
    ),
    "A Dying World: 700AF - Beaten Path Building before gate": FF132LocationData(
        region="h_dd_AD0700",
        address=369,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_004"
    ),
    "A Dying World: 700AF - The Farseers' Settlement West": FF132LocationData(
        region="h_dd_AD0700",
        address=370,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_001"
    ),
    "A Dying World: 700AF - The Farseers' Settlement East": FF132LocationData(
        region="h_dd_AD0700",
        address=371,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_005"
    ),
    "A Dying World: 700AF - The Farseers' Settlement South": FF132LocationData(
        region="h_dd_AD0700",
        address=372,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_006"
    ),
    "A Dying World: 700AF - The Farseers' Settlement Near Shop": FF132LocationData(
        region="h_dd_AD0700",
        address=373,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_map"
    ),
    "A Dying World: 700AF - The Farseers' Settlement Northeast": FF132LocationData(
        region="h_dd_AD0700",
        address=374,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_aaea_reopt"
    ),
    "A Dying World: 700AF - The Farseers' Relic behind wall": FF132LocationData(
        region="h_dd_AD0700",
        address=375,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_002"
    ),
    "A Dying World: 700AF - Abyssal Fissure Fragment Throw": FF132LocationData(
        region="h_dd_AD0700",
        address=376,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_009"
    ),
    "A Dying World: 700AF - Abyssal Fissure Fragment Near Chocobo": FF132LocationData(
        region="h_dd_AD0700",
        address=377,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_012"
    ),
    "A Dying World: 700AF - The Farseers' Settlement Fragment In Well": FF132LocationData(
        region="h_dd_AD0700",
        address=378,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_003"
    ),
    "A Dying World: 700AF - The Farseers' Relic Oracle Drive": FF132LocationData(
        region="h_dd_AD0700",
        address=379,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_ddha_opts1"
    ),
    "A Dying World: 700AF - Gogmagog Fragment Gamma": FF132LocationData(
        region="h_dd_AD0700",
        address=380,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_ddha001"
    ),
    "Vile Peaks: 200AF - Falcon's Last Light": FF132LocationData(
        region="h_vp_AD0200",
        address=381,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_vpca005"
    ),
    "Vile Peaks: 200AF - Torreno's Last Light": FF132LocationData(
        region="h_vp_AD0200",
        address=382,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_vpca001"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Central northwest": FF132LocationData(
        region="h_vp_AD0010",
        address=383,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_011"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Central west": FF132LocationData(
        region="h_vp_AD0010",
        address=384,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_002"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin East": FF132LocationData(
        region="h_vp_AD0010",
        address=385,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_003"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Circular platform": FF132LocationData(
        region="h_vp_AD0010",
        address=386,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_005"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Final ledge": FF132LocationData(
        region="h_vp_AD0010",
        address=387,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_007"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Central east": FF132LocationData(
        region="h_vp_AD0010",
        address=388,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_008"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Central southwest reveal": FF132LocationData(
        region="h_vp_AD0010",
        address=389,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_009"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin North alcove": FF132LocationData(
        region="h_vp_AD0010",
        address=390,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_010"
    ),
    "Vile Peaks: 10AF - Baxter's Last Light": FF132LocationData(
        region="h_vp_AD0010",
        address=391,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zfrgcmn_vpba001"
    ),
    "Vile Peaks: 200AF/10AF - Dismal Dunescape North Advanced reveal": FF132LocationData(
        region="h_vp_AD0010|h_vp_AD0200",
        address=392,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_004"
    ),
    "Vile Peaks: 200AF/10AF - Another Man's Treasure West alcove": FF132LocationData(
        region="h_vp_AD0010|h_vp_AD0200",
        address=393,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_001"
    ),
    "Vile Peaks: 200AF/10AF - Another Man's Treasure West": FF132LocationData(
        region="h_vp_AD0010|h_vp_AD0200",
        address=394,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="tre_vpba_006"
    ),
    "Vile Peaks: 200AF/10AF - Map of the Vile Peaks": FF132LocationData(
        region="h_vp_AD0010|h_vp_AD0200",
        address=395,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="ztmap_vp"
    ),
    "Valhalla: ???AF - Paradox Scope": FF132LocationData(
        region="h_va_NA0000",
        address=396,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_acfa002"
    ),
    "Archylte Steppe: ???AF - Transcript: A Giant Mistake": FF132LocationData(
        region="h_gd_NA0900",
        address=397,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe001"
    ),
    "Oerba: 900AF - Transcript: Vanille's Truth": FF132LocationData(
        region="h_gw_AD0900",
        address=398,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe002"
    ),
    "Sunleth Waterscape: 900AF - Transcript: Mog's Marvelous Flan Plan": FF132LocationData(
        region="h_sn_AD0900",
        address=399,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe003"
    ),
    "Augusta Tower: 900AF - Transcript: Test Subjects": FF132LocationData(
        region="h_gt_AD0900",
        address=400,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe004"
    ),
    "Academia: 4XXAF - Transcript: The Future Is Hope": FF132LocationData(
        region="h_aa_AD0400",
        address=401,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe005"
    ),
    "New Bodhum: 900AF - Transcript: Beneath a Timeless Sky": FF132LocationData(
        region="h_hm_AD0900",
        address=402,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe006"
    ),
    "A Dying World: ???AF - Transcript: Heir to Chaos": FF132LocationData(
        region="h_dd_NA0900",
        address=403,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe007"
    ),
    "New Bodhum: 3AF - Transcript: Fate and Freedom": FF132LocationData(
        region="h_hp_AD0003",
        address=404,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zfrgcmn_pdxe008"
    ),
    "Bresha Ruins: 5AF - Progressive Shop Level (1)": FF132LocationData(
        region="h_bj_AD0005",
        address=405,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_01"
    ),
    "Yaschas Massif: 10AF - Progressive Shop Level (2)": FF132LocationData(
        region="h_gy_AD0010",
        address=406,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_02"
    ),
    "Oerba: 200AF - Progressive Shop Level (3)": FF132LocationData(
        region="h_gw_AD0200",
        address=407,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_03"
    ),
    "Sunleth Waterscape: 300AF - Progressive Shop Level (4)": FF132LocationData(
        region="h_sn_AD0300",
        address=408,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_04"
    ),
    "Archylte Steppe: ???AF - Progressive Shop Level (5)": FF132LocationData(
        region="h_gd_NA0000",
        address=409,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_05"
    ),
    "Academia: 400AF - Progressive Shop Level (6)": FF132LocationData(
        region="h_ac_AD0400",
        address=410,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_06"
    ),
    "Augusta Tower: 200AF - Progressive Shop Level (7)": FF132LocationData(
        region="h_gt_AD0200",
        address=411,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_07"
    ),
    "Academia: 4XXAF - Progressive Shop Level (8)": FF132LocationData(
        region="h_aa_AD0400",
        address=412,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_08"
    ),
    "A Dying World: 700AF - Progressive Shop Level (9)": FF132LocationData(
        region="h_dd_AD0700",
        address=413,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_09"
    ),
    "Academia: 500AF - Progressive Shop Level (10)": FF132LocationData(
        region="h_ac_AD0500",
        address=414,
        classification=LocationProgressType.DEFAULT,
        type="treasure",
        str_id="zshop_level_10"
    ),
    "Valhalla: ???AF - Progressive Shop Level (11)": FF132LocationData(
        region="h_va_NA0000",
        address=415,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="zshop_level_11"
    ),
    "Academia: 4XXAF - Central Bridge Gate Search Item (1)": FF132LocationData(
        region="h_aa_AD0400",
        address=416,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_001:1"
    ),
    "Academia: 4XXAF - Central Bridge Gate Search Item (2)": FF132LocationData(
        region="h_aa_AD0400",
        address=417,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_001:2"
    ),
    "Academia: 4XXAF - Grand Avenue Search Item (1)": FF132LocationData(
        region="h_aa_AD0400",
        address=418,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_002:1"
    ),
    "Academia: 4XXAF - Grand Avenue Search Item (2)": FF132LocationData(
        region="h_aa_AD0400",
        address=419,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_002:2"
    ),
    "Academia: 4XXAF - Grand Avenue Search Item (3)": FF132LocationData(
        region="h_aa_AD0400",
        address=420,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_002:3"
    ),
    "Academia: 4XXAF - New Town Search Item (1)": FF132LocationData(
        region="h_aa_AD0400",
        address=421,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_003:1"
    ),
    "Academia: 4XXAF - New Town Search Item (2)": FF132LocationData(
        region="h_aa_AD0400",
        address=422,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_003:2"
    ),
    "Academia: 4XXAF - Research Facility Search Item (1)": FF132LocationData(
        region="h_aa_AD0400",
        address=423,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_004:1"
    ),
    "Academia: 4XXAF - Research Facility Search Item (2)": FF132LocationData(
        region="h_aa_AD0400",
        address=424,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_004:2"
    ),
    "Academia: 4XXAF - Research Facility Projector Search Item (1)": FF132LocationData(
        region="h_aa_AD0400",
        address=425,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_005:0"
    ),
    "Academia: 4XXAF - Research Facility Projector Search Item (2)": FF132LocationData(
        region="h_aa_AD0400",
        address=426,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_acea_005:2"
    ),
    "Bresha Ruins: 100AF/5AF/300AF - Echoes of the Past Search Item (1)": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=427,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_bjaa_001:1"
    ),
    "Bresha Ruins: 100AF/5AF/300AF - Echoes of the Past Search Item (2)": FF132LocationData(
        region="h_bj_AD0005|h_bj_AD0100|h_bj_AD0300",
        address=428,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_bjaa_001:2"
    ),
    "Bresha Ruins: 5AF - Excavation Site Atlas' Hand Search Item": FF132LocationData(
        region="h_bj_AD0005",
        address=429,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_bjaa_002:0"
    ),
    "Coliseum: ???AF - Coliseum Search Item (1)": FF132LocationData(
        region="h_cl_NA0000",
        address=430,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_clza_001:1"
    ),
    "Coliseum: ???AF - Coliseum Search Item (2)": FF132LocationData(
        region="h_cl_NA0000",
        address=431,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_clza_001:2"
    ),
    "Coliseum: ???AF - Coliseum Search Item (3)": FF132LocationData(
        region="h_cl_NA0000",
        address=432,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_clza_002:1"
    ),
    "Coliseum: ???AF - Coliseum Search Item (4)": FF132LocationData(
        region="h_cl_NA0000",
        address=433,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_clza_002:2"
    ),
    "Coliseum: ???AF - Coliseum Search Item (5)": FF132LocationData(
        region="h_cl_NA0000",
        address=434,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_clza_003:1"
    ),
    "Coliseum: ???AF - Coliseum Search Item (6)": FF132LocationData(
        region="h_cl_NA0000",
        address=435,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_clza_003:2"
    ),
    "A Dying World: 700AF - Beaten Path Search Item (1)": FF132LocationData(
        region="h_dd_AD0700",
        address=436,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_001:1"
    ),
    "A Dying World: 700AF - Beaten Path Search Item (2)": FF132LocationData(
        region="h_dd_AD0700",
        address=437,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_001:2"
    ),
    "A Dying World: 700AF - Beaten Path Search Item (3)": FF132LocationData(
        region="h_dd_AD0700",
        address=438,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_001:3"
    ),
    "A Dying World: 700AF - The Dead Sands Search Item (1)": FF132LocationData(
        region="h_dd_AD0700",
        address=439,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_002:1"
    ),
    "A Dying World: 700AF - The Dead Sands Search Item (2)": FF132LocationData(
        region="h_dd_AD0700",
        address=440,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_002:2"
    ),
    "A Dying World: 700AF - The Dead Sands Search Item (3)": FF132LocationData(
        region="h_dd_AD0700",
        address=441,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_002:3"
    ),
    "A Dying World: 700AF - The Border Search Item (1)": FF132LocationData(
        region="h_dd_AD0700",
        address=442,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_003:1"
    ),
    "A Dying World: 700AF - The Border Search Item (2)": FF132LocationData(
        region="h_dd_AD0700",
        address=443,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_003:2"
    ),
    "A Dying World: 700AF - Abyssal Fissure Search Item (1)": FF132LocationData(
        region="h_dd_AD0700",
        address=444,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_004:1"
    ),
    "A Dying World: 700AF - Abyssal Fissure Search Item (2)": FF132LocationData(
        region="h_dd_AD0700",
        address=445,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_004:2"
    ),
    "A Dying World: 700AF - The Black Sands Chocolina Search Item (1)": FF132LocationData(
        region="h_dd_AD0700",
        address=446,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_005:1"
    ),
    "A Dying World: 700AF - The Black Sands Chocolina Search Item (2)": FF132LocationData(
        region="h_dd_AD0700",
        address=447,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_005:2"
    ),
    "A Dying World: 700AF - The Black Sands Chocolina Search Item (3)": FF132LocationData(
        region="h_dd_AD0700",
        address=448,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_ddha_005:3"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Flower Patch Search Item (1)": FF132LocationData(
        region="h_gd_NA0000",
        address=449,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_001:0"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Flower Patch Search Item (2)": FF132LocationData(
        region="h_gd_NA0000",
        address=450,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_001:2"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes Lake Search Item": FF132LocationData(
        region="h_gd_NA0000",
        address=451,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_002:0"
    ),
    "Archylte Steppe: ???AF - Nomad Camp Search Item (1)": FF132LocationData(
        region="h_gd_NA0000",
        address=452,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_003:1"
    ),
    "Archylte Steppe: ???AF - Nomad Camp Search Item (2)": FF132LocationData(
        region="h_gd_NA0000",
        address=453,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_003:2"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Search Item (1)": FF132LocationData(
        region="h_gd_NA0000",
        address=454,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_004:1"
    ),
    "Archylte Steppe: ???AF - Plains of Eternity Search Item (2)": FF132LocationData(
        region="h_gd_NA0000",
        address=455,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_004:2"
    ),
    "Archylte Steppe: ???AF - Grave Ridge Search Item (1)": FF132LocationData(
        region="h_gd_NA0000",
        address=456,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_005:1"
    ),
    "Archylte Steppe: ???AF - Grave Ridge Search Item (2)": FF132LocationData(
        region="h_gd_NA0000",
        address=457,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_005:2"
    ),
    "Archylte Steppe: ???AF - Grave Ridge Search Item (3)": FF132LocationData(
        region="h_gd_NA0000",
        address=458,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_005:3"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes Search Item (1)": FF132LocationData(
        region="h_gd_NA0000",
        address=459,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_006:1"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes Search Item (2)": FF132LocationData(
        region="h_gd_NA0000",
        address=460,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_006:2"
    ),
    "Archylte Steppe: ???AF - Clearwater Marshes Search Item (3)": FF132LocationData(
        region="h_gd_NA0000",
        address=461,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gdza_006:3"
    ),
    "Augusta Tower: 200AF - Augusta 200 Search Item (1)": FF132LocationData(
        region="h_gt_AD0200",
        address=462,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtca_001:1"
    ),
    "Augusta Tower: 200AF - Augusta 200 Search Item (2)": FF132LocationData(
        region="h_gt_AD0200",
        address=463,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtca_001:2"
    ),
    "Augusta Tower: 300AF - 12th Floor Search Item (1)": FF132LocationData(
        region="h_gt_AD0300",
        address=464,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_001:1"
    ),
    "Augusta Tower: 300AF - 12th Floor Search Item (2)": FF132LocationData(
        region="h_gt_AD0300",
        address=465,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_001:2"
    ),
    "Augusta Tower: 300AF - 14th Floor Search Item (1)": FF132LocationData(
        region="h_gt_AD0300",
        address=466,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_002:1"
    ),
    "Augusta Tower: 300AF - 14th Floor Search Item (2)": FF132LocationData(
        region="h_gt_AD0300",
        address=467,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_002:2"
    ),
    "Augusta Tower: 300AF - 15th Floor Search Item (1)": FF132LocationData(
        region="h_gt_AD0300",
        address=468,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_003:1"
    ),
    "Augusta Tower: 300AF - 15th Floor Search Item (2)": FF132LocationData(
        region="h_gt_AD0300",
        address=469,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_003:2"
    ),
    "Augusta Tower: 300AF - 13th Floor Search Item (1)": FF132LocationData(
        region="h_gt_AD0300",
        address=470,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_004:1"
    ),
    "Augusta Tower: 300AF - 13th Floor Search Item (2)": FF132LocationData(
        region="h_gt_AD0300",
        address=471,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gtda_004:2"
    ),
    "Oerba: 200AF - Village Proper Search Item (1)": FF132LocationData(
        region="h_gw_AD0200",
        address=472,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gwca_001:1"
    ),
    "Oerba: 200AF - Village Proper Search Item (2)": FF132LocationData(
        region="h_gw_AD0200",
        address=473,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gwca_001:2"
    ),
    "Oerba: 200AF - Ashensand Search Item (1)": FF132LocationData(
        region="h_gw_AD0200",
        address=474,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gwca_002:1"
    ),
    "Oerba: 200AF - Ashensand Search Item (2)": FF132LocationData(
        region="h_gw_AD0200",
        address=475,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gwca_002:2"
    ),
    "Oerba: 200AF - Village Proper Tree Search Item": FF132LocationData(
        region="h_gw_AD0200",
        address=476,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gwca_003:0"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Search Item (1)": FF132LocationData(
        region="h_gy_AD0010",
        address=477,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_001:1"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Search Item (2)": FF132LocationData(
        region="h_gy_AD0010",
        address=478,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_001:2"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Chasm Near Chocolina Search Item (1)": FF132LocationData(
        region="h_gy_AD0010",
        address=479,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_002:1"
    ),
    "Yaschas Massif: 10AF - Pass of Paddra Chasm Near Chocolina Search Item (2)": FF132LocationData(
        region="h_gy_AD0010",
        address=480,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_002:2"
    ),
    "Yaschas Massif: 10AF - Paddreaean Archaeopolis Search Item (1)": FF132LocationData(
        region="h_gy_AD0010",
        address=481,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_003:1"
    ),
    "Yaschas Massif: 10AF - Paddreaean Archaeopolis Search Item (2)": FF132LocationData(
        region="h_gy_AD0010",
        address=482,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_003:2"
    ),
    "Yaschas Massif: 10AF - Paddreaean Archaeopolis Search Item (3)": FF132LocationData(
        region="h_gy_AD0010",
        address=483,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_003:3"
    ),
    "Yaschas Massif: 10AF - Paddreaean Archaeopolis Near Fragment Search Item (1)": FF132LocationData(
        region="h_gy_AD0010",
        address=484,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_004:1"
    ),
    "Yaschas Massif: 10AF - Paddreaean Archaeopolis Near Fragment Search Item (2)": FF132LocationData(
        region="h_gy_AD0010",
        address=485,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_004:2"
    ),
    "Yaschas Massif: 1XAF - Paddreaean Archaeopolis Top Search Item (1)": FF132LocationData(
        region="h_gh_AD0010",
        address=486,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_005:1"
    ),
    "Yaschas Massif: 1XAF - Paddreaean Archaeopolis Top Search Item (2)": FF132LocationData(
        region="h_gh_AD0010",
        address=487,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_gyaa_005:2"
    ),
    "New Bodhum: 3AF - NORA House Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=488,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_001:0"
    ),
    "New Bodhum: 3AF - NORA House Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=489,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_001:2"
    ),
    "New Bodhum: 3AF - Town Square Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=490,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_002:1"
    ),
    "New Bodhum: 3AF - Town Square Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=491,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_002:2"
    ),
    "New Bodhum: 3AF - Winding Way Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=492,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_003:1"
    ),
    "New Bodhum: 3AF - Winding Way Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=493,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_003:2"
    ),
    "New Bodhum: 3AF - Meteorite Impact Site Gate Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=494,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_004:1"
    ),
    "New Bodhum: 3AF - Meteorite Impact Site Gate Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=495,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_004:2"
    ),
    "New Bodhum: 3AF - Meteorite Impact Site Gate Search Item (3)": FF132LocationData(
        region="h_hm_AD0003",
        address=496,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_004:3"
    ),
    "New Bodhum: 3AF - Tidal Shallows Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=497,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_005:0"
    ),
    "New Bodhum: 3AF - Tidal Shallows Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=498,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_005:2"
    ),
    "New Bodhum: 3AF - NORA House Roof Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=499,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_006:0"
    ),
    "New Bodhum: 3AF - NORA House Roof Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=500,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_006:2"
    ),
    "New Bodhum: 3AF - Pier Search Item (1)": FF132LocationData(
        region="h_hm_AD0003",
        address=501,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_007:0"
    ),
    "New Bodhum: 3AF - Pier Search Item (2)": FF132LocationData(
        region="h_hm_AD0003",
        address=502,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_007:2"
    ),
    "New Bodhum: 3AF - Pier Search Item (3)": FF132LocationData(
        region="h_hm_AD0003",
        address=503,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmaa_007:3"
    ),
    "New Bodhum: 700AF - Town Square Search Item (3)": FF132LocationData(
        region="h_hm_AD0700",
        address=504,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmha_001:1"
    ),
    "New Bodhum: 700AF - Town Square Search Item (4)": FF132LocationData(
        region="h_hm_AD0700",
        address=505,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmha_001:2"
    ),
    "New Bodhum: 700AF - Town Square Search Item (5)": FF132LocationData(
        region="h_hm_AD0700",
        address=506,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmha_002:1"
    ),
    "New Bodhum: 700AF - Town Square Search Item (6)": FF132LocationData(
        region="h_hm_AD0700",
        address=507,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmha_002:2"
    ),
    "New Bodhum: 700AF - Town Square Search Item (7)": FF132LocationData(
        region="h_hm_AD0700",
        address=508,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmha_003:1"
    ),
    "New Bodhum: 700AF - Town Square Search Item (8)": FF132LocationData(
        region="h_hm_AD0700",
        address=509,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_hmha_003:2"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail or Generic Sunleth Search Item (1)": FF132LocationData(
        region="h_sn_AD0300",
        address=510,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_snda_001:1"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail or Generic Sunleth Search Item (2)": FF132LocationData(
        region="h_sn_AD0300",
        address=511,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_snda_001:2"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail or Generic Sunleth Search Item (3)": FF132LocationData(
        region="h_sn_AD0300",
        address=512,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_snda_001:3"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail North Miniflan Search Item (1)": FF132LocationData(
        region="h_sn_AD0300",
        address=513,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_snda_002:0"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail North Miniflan Search Item (2)": FF132LocationData(
        region="h_sn_AD0300",
        address=514,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_snda_002:2"
    ),
    "Sunleth Waterscape: 300AF - Animal Trail North Miniflan Search Item (3)": FF132LocationData(
        region="h_sn_AD0300",
        address=515,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_snda_002:3"
    ),
    "Void Beyond - Throne of the Goddess Search Item (1)": FF132LocationData(
        region="h_sp_NA0001",
        address=516,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_spza_001:1"
    ),
    "Void Beyond - Throne of the Goddess Search Item (2)": FF132LocationData(
        region="h_sp_NA0001",
        address=517,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_spza_001:2"
    ),
    "Vile Peaks: 10AF - Dismal Dunescape Search Item (1)": FF132LocationData(
        region="h_vp_AD0010",
        address=518,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_001:1"
    ),
    "Vile Peaks: 10AF - Dismal Dunescape Search Item (2)": FF132LocationData(
        region="h_vp_AD0010",
        address=519,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_001:2"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Search Item (1)": FF132LocationData(
        region="h_vp_AD0010",
        address=520,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_002:1"
    ),
    "Vile Peaks: 10AF - Wrack and Ruin Search Item (2)": FF132LocationData(
        region="h_vp_AD0010",
        address=521,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_002:2"
    ),
    "Vile Peaks: 200AF - Another Man's Treasure Search Item (1)": FF132LocationData(
        region="h_vp_AD0200",
        address=522,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_003:1"
    ),
    "Vile Peaks: 200AF - Another Man's Treasure Search Item (2)": FF132LocationData(
        region="h_vp_AD0200",
        address=523,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_003:2"
    ),
    "Vile Peaks: 200AF - Another Man's Treasure Search Item (3)": FF132LocationData(
        region="h_vp_AD0200",
        address=524,
        classification=LocationProgressType.EXCLUDED,
        type="treasure",
        str_id="search_vpba_003:3"
    ),
}

location_table = {location_name: location_data.address for location_name, location_data in location_data_table.items()}