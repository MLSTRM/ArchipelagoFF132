from typing import Dict, NamedTuple


class FF132EventData(NamedTuple):
    region: str
    item: str


event_data_table: Dict[str, FF132EventData] = {
    "Starting Area Unlocked Event (1)": FF132EventData(
        region="Historia Crux",
        item="hs_hmaa_def"
    ),
    "Win! Event (1)": FF132EventData(
        region="h_va_NA0000",
        item="Victory"
    ),
    "Access Key 51 Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="key_access_51"
    ),
    "Access Key 52 Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="key_access_52"
    ),
    "Top Floor Access Key Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="key_access_la"
    ),
    "Mutantomato Weakened Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="mutantomato_weakened"
    ),
    "Defeat Mutantomato Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="boss_mutantomato"
    ),
    "Restoration Artefact exchange Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="opt_ghsn02_ac"
    ),
    "Sunleth Mysterious Artefact Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="key_unk_s_opt"
    ),
    "Illusionary Artefact exchange Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="opt_ghsn01_cs"
    ),
    "Yaschas Mysterious Artefact Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="key_unk_y_opt"
    ),
    "Heart Prism Event (1)": FF132EventData(
        region="h_hm_AD0003",
        item="frg_hm_1"
    ),
    "Weaken Atlas Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="atlas_weakened"
    ),
    "Defeat Atlas Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="boss_atlas"
    ),
    "Ghast Fragment Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_1"
    ),
    "Unio Mystica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_2"
    ),
    "Start Ars Symphonica Quest Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_3_init"
    ),
    "Ars Symphonica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_3"
    ),
    "Start Anima Miseria Quest Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_8_init"
    ),
    "Anima Miseria Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_8"
    ),
    "Kalavinka Fragment Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_9"
    ),
    "Rhuthenium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_10"
    ),
    "Rhodium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_11"
    ),
    "Palladium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_12"
    ),
    "Osmium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_13"
    ),
    "Start Adamantite Ring Quest Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_14_init"
    ),
    "Adamantite Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_14"
    ),
    "Platinum Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_bj_15"
    ),
    "Mythril Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_bj_16"
    ),
    "Iridium Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_bj_17"
    ),
    "Control Device Password 2 Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_bj_18"
    ),
    "Misery's Bead Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="frg_gy_2"
    ),
    "Innocence's Sacred Sphere Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="frg_gy_5"
    ),
    "Sword of Lachesis Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_gy_6"
    ),
    "Orb of Clotho Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_gy_8"
    ),
    "Mirror of Atropos Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_gy_9"
    ),
    "Schwertleite's Flower Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_gy_10"
    ),
    "Helmwige's Nightshade Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_gy_11"
    ),
    "Siegrune's Spiritbloom Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_gy_12"
    ),
    "Rossweisse Skyblossom Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_gy_13"
    ),
    "Book of Shambala Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_gy_14"
    ),
    "Control Device Password 1 Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_gy_17"
    ),
    "Ugallu Fragment Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_gy_18"
    ),
    "Waltraute's Flower Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_gy_19"
    ),
    "Gerhilde's Blossom Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_gy_20"
    ),
    "Ortlinde's Bloom Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_gy_21"
    ),
    "Book of Avalon Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_gy_22"
    ),
    "Time's Coral Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="frg_pzl_gwca003"
    ),
    "Black Hole Gem Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_gd_1"
    ),
    "Woolly Stone Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_gd_7"
    ),
    "Academic Rank: Paradox Professor Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_ac_2"
    ),
    "Travel Guide: New Bodhum Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Bresha Ruins Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Yaschas Massif Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Oerba Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Sunleth Waterscape Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Academia Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Augusta Tower Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Vile Peaks Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: Archylte Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Travel Guide: A Dying World Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_map_complete"
    ),
    "Idea Circuit Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="frg_gt_2"
    ),
    "Enigma Codex Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="frg_gt_3"
    ),
    "Difference Engine Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="frg_gt_4"
    ),
    "Gogmagog Fragment Gamma Event (1)": FF132EventData(
        region="h_dd_AD0700",
        item="frg_cmn_ddha001"
    ),
}
