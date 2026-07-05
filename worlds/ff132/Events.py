from typing import Dict, NamedTuple


class FF132EventData(NamedTuple):
    region: str
    item: str


event_data_table: Dict[str, FF132EventData] = {
    "Starting Area Unlocked Event (1)": FF132EventData(
        region="Historia Crux",
        item="hs_hmaa_def"
    ),
    "Defeat Gogmagog Alpha Event (1)": FF132EventData(
        region="h_hm_AD0003",
        item="boss_gog_1"
    ),
    "Defeat Gogmagog Beta Event (1)": FF132EventData(
        region="h_hm_AD0003",
        item="boss_gog_2"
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
    "Weaken Atlas Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="atlas_weakened"
    ),
    "Defeat Atlas (Weakened) Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="boss_atlas"
    ),
    "Restoration Artefact exchange Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="opt_ghsn02_ac"
    ),
    "Sunleth Mysterious Artefact Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="key_unk_s_opt"
    ),
    "Defeat Aloeidai Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="boss_aloeidai"
    ),
    "Defeat Caius (Oerba) Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="boss_caius_1"
    ),
    "Defeat Faeryl Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="boss_faeryl"
    ),
    "Defeat Zenobia Event (1)": FF132EventData(
        region="h_ac_AD0400",
        item="boss_zenobia"
    ),
    "Defeat Proto Fal'Cie Adam Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="boss_adam"
    ),
    "Defeat Caius (Void Beyond) Event (1)": FF132EventData(
        region="h_sp_NA0100",
        item="boss_caius_2"
    ),
    "Defeat Gogmagog Gamma Event (1)": FF132EventData(
        region="h_dd_AD0700",
        item="boss_gog_3"
    ),
    "Defeat Pacos Amethyst/Luvulite Event (1)": FF132EventData(
        region="h_ac_AD0500",
        item="boss_pacos"
    ),
    "Defeat Kalavinka Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="boss_kalavinka"
    ),
    "Defeat Ugallu Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="boss_ugallu"
    ),
    "Defeat Gorgyra Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="boss_gorgyra"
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
        item="frg_itm_hmaa001"
    ),
    "Ghast Fragment Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_mon_bjaa001"
    ),
    "Unio Mystica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_itm_bjaa003"
    ),
    "Start Ars Symphonica Quest Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_3_init"
    ),
    "Ars Symphonica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_itm_bjaa004"
    ),
    "Vita Lyrica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_itm_bjaa001"
    ),
    "Start Anima Miseria Quest Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_8_init"
    ),
    "Anima Miseria Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_itm_bjaa002"
    ),
    "Kalavinka Fragment Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_cmn_bjba004"
    ),
    "Rhuthenium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_cmn_bjba001"
    ),
    "Start Rhodium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_11_init"
    ),
    "Rhodium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_cmn_bjba002"
    ),
    "Palladium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_itm_bjba002"
    ),
    "Osmium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_itm_bjba001"
    ),
    "Start Adamantite Ring Quest Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_14_init"
    ),
    "Adamantite Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_cmn_bjba003"
    ),
    "Platinum Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_cmn_bjda001"
    ),
    "Mythril Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_cmn_bjda002"
    ),
    "Iridium Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_itm_bjda001"
    ),
    "Control Device Password 2 Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="frg_pzl_bjda001"
    ),
    "Misery's Bead Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="frg_itm_gyaa001"
    ),
    "Amur's Sphere Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="frg_itm_gyaa003"
    ),
    "Innocence's Sacred Sphere Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="frg_itm_gyaa002"
    ),
    "Sword of Lachesis Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_itm_gyaa006"
    ),
    "Gorgyra Fragment Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_mon_gyaa001"
    ),
    "Orb of Clotho Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_itm_gyaa004"
    ),
    "Mirror of Atropos Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="frg_itm_gyaa005"
    ),
    "Schwertleite's Flower Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_itm_gyaa009"
    ),
    "Helmwige's Nightshade Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_itm_gyaa010"
    ),
    "Siegrune's Spiritbloom Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_itm_gyaa011"
    ),
    "Rossweisse Skyblossom Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_itm_gyaa012"
    ),
    "Book of Shambala Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_pzl_gyaa002"
    ),
    "Book of Valhalla Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="frg_pzl_gyaa003"
    ),
    "Control Device Password 1 Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_lqz_gyaa001"
    ),
    "Ugallu Fragment Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_mon_gyaa002"
    ),
    "Waltraute's Flower Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_cmn_gyaa002"
    ),
    "Gerhilde's Blossom Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_itm_gyaa007"
    ),
    "Ortlinde's Bloom Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_itm_gyaa008"
    ),
    "Book of Avalon Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="frg_pzl_gyaa001"
    ),
    "Time's Stardust Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="frg_pzl_gwca001"
    ),
    "Time's Shell Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="frg_pzl_gwca002"
    ),
    "Time's Coral Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="frg_pzl_gwca003"
    ),
    "Spinning Moonstone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca004"
    ),
    "Sparkling Runestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca005"
    ),
    "Astonishing Limestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca006"
    ),
    "Thrilling Milestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca007"
    ),
    "Lovely Starstone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca008"
    ),
    "Bubbly Stone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca009"
    ),
    "Scorching Firestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca010"
    ),
    "Dewy Bloodstone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca011"
    ),
    "Mossy Rosetta Stone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="frg_pzl_gwca012"
    ),
    "Bittersweet Chiffon Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca013"
    ),
    "Temulous Muffin Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca014"
    ),
    "Beloved Cinnamon Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca015"
    ),
    "Selfish Pancake Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca016"
    ),
    "Farewell Madeleine Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca017"
    ),
    "Teatime Mont Blanc Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca018"
    ),
    "Dishonest Mille-feuille Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca019"
    ),
    "Pink Parfait Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="frg_pzl_gwca020"
    ),
    "Black Hole Gem Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_cmn_gdza001"
    ),
    "Goblin Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_mon_gdza001"
    ),
    "Fragment of Invincibility Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_cmn_gdza008"
    ),
    "Ochu Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_mon_gdza003"
    ),
    "Long Gui Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_cmn_gdza002"
    ),
    "Yomi Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_cmn_gdza009"
    ),
    "Woolly Stone Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="frg_itm_gdza001"
    ),
    "Chocobo access Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="gd_choco"
    ),
    "Chocochick Down Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="frg_cmn_csza003"
    ),
    "Priceless Gift Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="key_casino_prz"
    ),
    "Setzer's Dice Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="key_casino_dice"
    ),
    "Lucky Coin Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="frg_cmn_csza001"
    ),
    "Chaos Crystal Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="key_chaos_cly"
    ),
    "Idea Circuit Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="frg_itm_gtca001"
    ),
    "Enigma Codex Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="frg_itm_gtca002"
    ),
    "Difference Engine Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="frg_itm_gtca003"
    ),
    "Entropy Board Event (1)": FF132EventData(
        region="h_gt_AD0300",
        item="frg_cmn_gtda001"
    ),
    "Twilight Fragment Alpha Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="frg_cmn_vpba003"
    ),
    "Ray's Last Light Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="frg_cmn_vpba002"
    ),
    "Sarge's Last Light Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="frg_cmn_vpba005"
    ),
    "Falcon's Compass Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="frg_cmn_vpca004"
    ),
    "Twilight Fragment Beta Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="frg_cmn_vpca003"
    ),
    "Thunder's Last Light Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="frg_cmn_vpca006"
    ),
    "Blitz Squadron Mission Report Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="frg_cmn_vpca002"
    ),
    "Words of Light Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="frg_cmn_vpca008"
    ),
    "Father's Song Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="frg_cmn_vpca007"
    ),
    "Academic Rank: Monster Professor Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_cmn_aaea001"
    ),
    "Quiz Rank: Private Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_lqz_aaea001"
    ),
    "Quiz Rank: Sergeant Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_lqz_aaea002"
    ),
    "Quiz Rank: Lieutenant Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_lqz_aaea003"
    ),
    "Quiz Rank: Colonel Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_lqz_aaea004"
    ),
    "Quiz Rank: General Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_lqz_aaea005"
    ),
    "Stoic Virtue Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_cmn_aaea002"
    ),
    "Epicurean Song Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_cmn_aaea003"
    ),
    "Lyceum Knowledge Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_cmn_aaea004"
    ),
    "Academia Wisdom Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="frg_cmn_aaea003"
    ),
    "Access h_va_NA0000 Event (1)": FF132EventData(
        region="h_va_NA0000",
        item="access_h_va_NA0000"
    ),
    "Access h_va_NA0001 Event (1)": FF132EventData(
        region="h_va_NA0001",
        item="access_h_va_NA0001"
    ),
    "Access h_hm_AD0003 Event (1)": FF132EventData(
        region="h_hm_AD0003",
        item="access_h_hm_AD0003"
    ),
    "Access h_hm_AD0700 Event (1)": FF132EventData(
        region="h_hm_AD0700",
        item="access_h_hm_AD0700"
    ),
    "Access h_hm_AD0900 Event (1)": FF132EventData(
        region="h_hm_AD0900",
        item="access_h_hm_AD0900"
    ),
    "Access h_hp_AD0003 Event (1)": FF132EventData(
        region="h_hp_AD0003",
        item="access_h_hp_AD0003"
    ),
    "Access h_bj_AD0005 Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="access_h_bj_AD0005"
    ),
    "Access h_bj_AD0100 Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="access_h_bj_AD0100"
    ),
    "Access h_bj_AD0300 Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="access_h_bj_AD0300"
    ),
    "Access h_gy_AD0010 Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="access_h_gy_AD0010"
    ),
    "Access h_gy_AD0100 Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="access_h_gy_AD0100"
    ),
    "Access h_gy_AD0200 Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="access_h_gy_AD0200"
    ),
    "Access h_gh_AD0010 Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="access_h_gh_AD0010"
    ),
    "Access h_gw_AD0200 Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="access_h_gw_AD0200"
    ),
    "Access h_gw_AD0300 Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="access_h_gw_AD0300"
    ),
    "Access h_gw_AD0400 Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="access_h_gw_AD0400"
    ),
    "Access h_gw_AD0900 Event (1)": FF132EventData(
        region="h_gw_AD0900",
        item="access_h_gw_AD0900"
    ),
    "Access h_sn_AD0300 Event (1)": FF132EventData(
        region="h_sn_AD0300",
        item="access_h_sn_AD0300"
    ),
    "Access h_sn_AD0400 Event (1)": FF132EventData(
        region="h_sn_AD0400",
        item="access_h_sn_AD0400"
    ),
    "Access h_sn_AD0900 Event (1)": FF132EventData(
        region="h_sn_AD0900",
        item="access_h_sn_AD0900"
    ),
    "Access h_cl_NA0000 Event (1)": FF132EventData(
        region="h_cl_NA0000",
        item="access_h_cl_NA0000"
    ),
    "Access h_cl_NA0001 Event (1)": FF132EventData(
        region="h_cl_NA0001",
        item="access_h_cl_NA0001"
    ),
    "Access h_gd_NA0000 Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="access_h_gd_NA0000"
    ),
    "Access h_gd_NA0900 Event (1)": FF132EventData(
        region="h_gd_NA0900",
        item="access_h_gd_NA0900"
    ),
    "Access h_cs_NA0000 Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="access_h_cs_NA0000"
    ),
    "Access h_cs_NA0001 Event (1)": FF132EventData(
        region="h_cs_NA0001",
        item="access_h_cs_NA0001"
    ),
    "Access h_ac_AD0400 Event (1)": FF132EventData(
        region="h_ac_AD0400",
        item="access_h_ac_AD0400"
    ),
    "Access h_ac_AD0500 Event (1)": FF132EventData(
        region="h_ac_AD0500",
        item="access_h_ac_AD0500"
    ),
    "Access h_aa_AD0400 Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="access_h_aa_AD0400"
    ),
    "Access h_gt_AD0200 Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="access_h_gt_AD0200"
    ),
    "Access h_gt_AD0300 Event (1)": FF132EventData(
        region="h_gt_AD0300",
        item="access_h_gt_AD0300"
    ),
    "Access h_gt_AD0900 Event (1)": FF132EventData(
        region="h_gt_AD0900",
        item="access_h_gt_AD0900"
    ),
    "Access h_vp_AD0010 Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="access_h_vp_AD0010"
    ),
    "Access h_vp_AD0200 Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="access_h_vp_AD0200"
    ),
    "Access h_dd_AD0700 Event (1)": FF132EventData(
        region="h_dd_AD0700",
        item="access_h_dd_AD0700"
    ),
    "Access h_dd_NA0900 Event (1)": FF132EventData(
        region="h_dd_NA0900",
        item="access_h_dd_NA0900"
    ),
    "Access h_sp_NA0001 Event (1)": FF132EventData(
        region="h_sp_NA0001",
        item="access_h_sp_NA0001"
    ),
    "Access h_sp_NA0100 Event (1)": FF132EventData(
        region="h_sp_NA0100",
        item="access_h_sp_NA0100"
    ),
    "Access Final Bosses Event (1)": FF132EventData(
        region="h_ac_AD0500",
        item="final_boss_access"
    ),
    "Win! Event (1)": FF132EventData(
        region="h_va_NA0000",
        item="Victory"
    ),
}
