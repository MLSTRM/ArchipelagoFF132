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
        item="Access Key 51"
    ),
    "Access Key 52 Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="Access Key 52"
    ),
    "Top Floor Access Key Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="Top Floor Access Key"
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
        item="Restoration Artefact"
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
        item="Illusionary Artefact"
    ),
    "Yaschas Mysterious Artefact Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="key_unk_y_opt"
    ),
    "Heart Prism Event (1)": FF132EventData(
        region="h_hm_AD0003",
        item="Heart Prism"
    ),
    "Ghast Fragment Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="Ghast Fragment"
    ),
    "Unio Mystica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="Unio Mystica"
    ),
    "Start Ars Symphonica Quest Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_3_init"
    ),
    "Ars Symphonica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="Ars Symphonica"
    ),
    "Vita Lyrica Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="Vita Lyrica"
    ),
    "Start Anima Miseria Quest Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="frg_bj_8_init"
    ),
    "Anima Miseria Event (1)": FF132EventData(
        region="h_bj_AD0005",
        item="Anima Miseria"
    ),
    "Kalavinka Fragment Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="Kalavinka Fragment"
    ),
    "Rhuthenium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="Ruthenium Ring"
    ),
    "Start Rhodium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_11_init"
    ),
    "Rhodium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="Rhodium Ring"
    ),
    "Palladium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="Palladium Ring"
    ),
    "Osmium Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="Osmium Ring"
    ),
    "Start Adamantite Ring Quest Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="frg_bj_14_init"
    ),
    "Adamantite Ring Event (1)": FF132EventData(
        region="h_bj_AD0100",
        item="Adamantite Ring"
    ),
    "Platinum Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="Platinum Ring"
    ),
    "Mythril Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="Mythril Ring"
    ),
    "Iridium Ring Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="Iridium Ring"
    ),
    "Control Device Password 2 Event (1)": FF132EventData(
        region="h_bj_AD0300",
        item="Control Device Password 2"
    ),
    "Misery's Bead Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="Misery's Bead"
    ),
    "Amur's Sphere Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="Amur's Sphere"
    ),
    "Innocence's Sacred Sphere Event (1)": FF132EventData(
        region="h_gy_AD0010",
        item="Innocence's Sacred Sphere"
    ),
    "Sword of Lachesis Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="Sword of Lachesis"
    ),
    "Gorgyra Fragment Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="Gorgyra Fragment"
    ),
    "Orb of Clotho Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="Orb of Clotho"
    ),
    "Mirror of Atropos Event (1)": FF132EventData(
        region="h_gh_AD0010",
        item="Mirror of Atropos"
    ),
    "Schwertleite's Flower Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="Schwertleite's Flower"
    ),
    "Helmwige's Nightshade Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="Helmwige's Nightshade"
    ),
    "Siegrune's Spiritbloom Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="Siegrune's Spiritbloom"
    ),
    "Rossweisse Skyblossom Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="Rossweisse Skyblossom"
    ),
    "Book of Shambala Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="Book of Shambala"
    ),
    "Book of Valhalla Event (1)": FF132EventData(
        region="h_gy_AD0100",
        item="Book of Valhalla"
    ),
    "Control Device Password 1 Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="Control Device Password 1"
    ),
    "Ugallu Fragment Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="Ugallu Fragment"
    ),
    "Waltraute's Flower Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="Waltraute's Flower"
    ),
    "Gerhilde's Blossom Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="Gerhilde's Blossom"
    ),
    "Ortlinde's Bloom Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="Ortlinde's Bloom"
    ),
    "Book of Avalon Event (1)": FF132EventData(
        region="h_gy_AD0200",
        item="Book of Avalon"
    ),
    "Time's Stardust Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="Time's Stardust"
    ),
    "Time's Shell Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="Time's Shell"
    ),
    "Time's Coral Event (1)": FF132EventData(
        region="h_gw_AD0200",
        item="Time's Coral"
    ),
    "Spinning Moonstone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Spinning Moonstone"
    ),
    "Sparkling Runestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Sparkling Runestone"
    ),
    "Astonishing Limestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Astonishing Limestone"
    ),
    "Thrilling Milestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Thrilling Milestone"
    ),
    "Lovely Starstone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Lovely Starstone"
    ),
    "Bubbly Stone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Bubbly Stone"
    ),
    "Scorching Firestone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Scorching Firestone"
    ),
    "Dewy Bloodstone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Dewy Bloodstone"
    ),
    "Mossy Rosetta Stone Event (1)": FF132EventData(
        region="h_gw_AD0300",
        item="Mossy Rosetta Stone"
    ),
    "Bittersweet Chiffon Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Bittersweet Chiffon"
    ),
    "Temulous Muffin Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Tremulous Muffin"
    ),
    "Beloved Cinnamon Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Beloved Cinnamon"
    ),
    "Selfish Pancake Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Selfish Pancake"
    ),
    "Farewell Madeleine Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Farewell Madeleine"
    ),
    "Teatime Mont Blanc Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Teatime Mont Blanc"
    ),
    "Dishonest Mille-feuille Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Dishonest Mille-feuille"
    ),
    "Pink Parfait Event (1)": FF132EventData(
        region="h_gw_AD0400",
        item="Pink Parfait"
    ),
    "Black Hole Gem Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Black Hole Gem"
    ),
    "Goblin Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Goblin Fragment"
    ),
    "Fragment of Invincibility Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Fragment of Invincibility"
    ),
    "Ochu Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Ochu Fragment"
    ),
    "Long Gui Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Long Gui Fragment"
    ),
    "Yomi Fragment Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Yomi Fragment"
    ),
    "Woolly Stone Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="Woolly Stone"
    ),
    "Chocobo access Event (1)": FF132EventData(
        region="h_gd_NA0000",
        item="gd_choco"
    ),
    "Chocochick Down Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="Chocochick Down"
    ),
    "Priceless Gift Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="Just 1 gil!"
    ),
    "Setzer's Dice Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="Setzer's Dice"
    ),
    "Lucky Coin Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="Lucky Coin"
    ),
    "Chaos Crystal Event (1)": FF132EventData(
        region="h_cs_NA0000",
        item="Chaos Crystal"
    ),
    "Idea Circuit Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="Idea Circuit"
    ),
    "Enigma Codex Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="Enigma Codex"
    ),
    "Difference Engine Event (1)": FF132EventData(
        region="h_gt_AD0200",
        item="Difference Engine"
    ),
    "Entropy Board Event (1)": FF132EventData(
        region="h_gt_AD0300",
        item="Entropy Board"
    ),
    "Twilight Fragment Alpha Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="Twilight Fragment Alpha"
    ),
    "Ray's Last Light Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="Ray's Last Light"
    ),
    "Sarge's Last Light Event (1)": FF132EventData(
        region="h_vp_AD0010",
        item="Sarge's Last Light"
    ),
    "Falcon's Compass Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="Falcon's Compass"
    ),
    "Twilight Fragment Beta Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="Twilight Fragment Beta"
    ),
    "Thunder's Last Light Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="Thunder's Last Light"
    ),
    "Blitz Squadron Mission Report Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="Blitz Squadron Mission Report"
    ),
    "Words of Light Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="Words of Light"
    ),
    "Father's Song Event (1)": FF132EventData(
        region="h_vp_AD0200",
        item="Father's Song"
    ),
    "Academic Rank: Monster Professor Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Academic Rank: Monster Professor"
    ),
    "Quiz Rank: Private Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Quiz Rank: Private"
    ),
    "Quiz Rank: Sergeant Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Quiz Rank: Sergeant"
    ),
    "Quiz Rank: Lieutenant Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Quiz Rank: Lieutenant"
    ),
    "Quiz Rank: Colonel Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Quiz Rank: Colonel"
    ),
    "Quiz Rank: General Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Quiz Rank: General"
    ),
    "Stoic Virtue Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Stoic Virtue"
    ),
    "Epicurean Song Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Epicurean Song"
    ),
    "Lyceum Knowledge Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Lyceum Knowledge"
    ),
    "Academia Wisdom Event (1)": FF132EventData(
        region="h_aa_AD0400",
        item="Epicurean Song"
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
    "Gysahl Greens in shop Event (1)": FF132EventData(
        region="Historia Crux",
        item="greens_in_shop"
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
