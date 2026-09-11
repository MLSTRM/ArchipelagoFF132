from typing import Dict, NamedTuple, Optional
from BaseClasses import Item, ItemClassification


class FF132Item(Item):
    game: str = "Final Fantasy XIII-2"


class FF132ItemData(NamedTuple):
    code: Optional[int] = None
    str_id: str = ""
    classification: ItemClassification = ItemClassification.filler
    category: str = ""
    weight: int = 0
    amount: int = 1
    duplicate_amount: int = 1
    traits: list = []


item_data_table: Dict[str, FF132ItemData] = {
    "Iron Bangle": FF132ItemData(
        code=1,
        str_id="acc_000_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Silver Bangle": FF132ItemData(
        code=2,
        str_id="acc_000_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Gold Bangle": FF132ItemData(
        code=3,
        str_id="acc_000_004",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Iron Bangle": FF132ItemData(
        code=4,
        str_id="acc_000_010",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Iron Bangle": FF132ItemData(
        code=5,
        str_id="acc_000_011",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Silver Bangle": FF132ItemData(
        code=6,
        str_id="acc_000_012",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Silver Bangle": FF132ItemData(
        code=7,
        str_id="acc_000_013",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Gold Bangle": FF132ItemData(
        code=8,
        str_id="acc_000_014",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Gold Bangle": FF132ItemData(
        code=9,
        str_id="acc_000_015",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Power Wristband": FF132ItemData(
        code=10,
        str_id="acc_000_100",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Brawler's Wristband": FF132ItemData(
        code=11,
        str_id="acc_000_101",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Kaiser Knuckles": FF132ItemData(
        code=12,
        str_id="acc_000_104",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Power Wristband": FF132ItemData(
        code=13,
        str_id="acc_000_105",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Power Wristband": FF132ItemData(
        code=14,
        str_id="acc_000_106",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Brawler's Wristband": FF132ItemData(
        code=15,
        str_id="acc_000_107",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Brawler's Wristband": FF132ItemData(
        code=16,
        str_id="acc_000_108",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Kaiser Knuckles": FF132ItemData(
        code=17,
        str_id="acc_000_109",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Magician's Mark": FF132ItemData(
        code=18,
        str_id="acc_000_200",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Shaman's Mark": FF132ItemData(
        code=19,
        str_id="acc_000_201",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Magistral Crest": FF132ItemData(
        code=20,
        str_id="acc_000_204",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Magician's Mark": FF132ItemData(
        code=21,
        str_id="acc_000_205",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Magician's Mark": FF132ItemData(
        code=22,
        str_id="acc_000_206",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Shaman's Mark": FF132ItemData(
        code=23,
        str_id="acc_000_207",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Shaman's Mark": FF132ItemData(
        code=24,
        str_id="acc_000_208",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Magistral Crest": FF132ItemData(
        code=25,
        str_id="acc_000_209",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Black Belt": FF132ItemData(
        code=26,
        str_id="acc_000_300",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "General's Belt": FF132ItemData(
        code=27,
        str_id="acc_000_301",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Black Belt": FF132ItemData(
        code=28,
        str_id="acc_000_303",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Black Belt": FF132ItemData(
        code=29,
        str_id="acc_000_304",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate General's Belt": FF132ItemData(
        code=30,
        str_id="acc_000_305",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable General's Belt": FF132ItemData(
        code=31,
        str_id="acc_000_306",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Rune Bracelet": FF132ItemData(
        code=32,
        str_id="acc_000_400",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Witch's Bracelet": FF132ItemData(
        code=33,
        str_id="acc_000_401",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Rune Bracelet": FF132ItemData(
        code=34,
        str_id="acc_000_403",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Rune Bracelet": FF132ItemData(
        code=35,
        str_id="acc_000_404",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Witch's Bracelet": FF132ItemData(
        code=36,
        str_id="acc_000_405",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Witch's Bracelet": FF132ItemData(
        code=37,
        str_id="acc_000_406",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Royal Armlet": FF132ItemData(
        code=38,
        str_id="acc_000_500",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Royal Armlet": FF132ItemData(
        code=39,
        str_id="acc_000_502",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Royal Armlet": FF132ItemData(
        code=40,
        str_id="acc_000_503",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Ember Ring": FF132ItemData(
        code=41,
        str_id="acc_001_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Blaze Ring": FF132ItemData(
        code=42,
        str_id="acc_001_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Ember Ring": FF132ItemData(
        code=43,
        str_id="acc_001_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Ember Ring": FF132ItemData(
        code=44,
        str_id="acc_001_004",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Blaze Ring": FF132ItemData(
        code=45,
        str_id="acc_001_005",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Blaze Ring": FF132ItemData(
        code=46,
        str_id="acc_001_006",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Frost Ring": FF132ItemData(
        code=47,
        str_id="acc_002_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Icicle Ring": FF132ItemData(
        code=48,
        str_id="acc_002_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Frost Ring": FF132ItemData(
        code=49,
        str_id="acc_002_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Frost Ring": FF132ItemData(
        code=50,
        str_id="acc_002_004",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Icicle Ring": FF132ItemData(
        code=51,
        str_id="acc_002_005",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Icicle Ring": FF132ItemData(
        code=52,
        str_id="acc_002_006",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Spark Ring": FF132ItemData(
        code=53,
        str_id="acc_003_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Fulmen Ring": FF132ItemData(
        code=54,
        str_id="acc_003_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Spark Ring": FF132ItemData(
        code=55,
        str_id="acc_003_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Spark Ring": FF132ItemData(
        code=56,
        str_id="acc_003_004",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Fulmen Ring": FF132ItemData(
        code=57,
        str_id="acc_003_005",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Fulmen Ring": FF132ItemData(
        code=58,
        str_id="acc_003_006",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Zephyr Ring": FF132ItemData(
        code=59,
        str_id="acc_005_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Gale Ring": FF132ItemData(
        code=60,
        str_id="acc_005_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Zephyr Ring": FF132ItemData(
        code=61,
        str_id="acc_005_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Zephyr Ring": FF132ItemData(
        code=62,
        str_id="acc_005_004",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Gale Ring": FF132ItemData(
        code=63,
        str_id="acc_005_005",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Gale Ring": FF132ItemData(
        code=64,
        str_id="acc_005_006",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Entite Ring": FF132ItemData(
        code=65,
        str_id="acc_007_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Entite Ring": FF132ItemData(
        code=66,
        str_id="acc_007_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Entite Ring": FF132ItemData(
        code=67,
        str_id="acc_007_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Metal Armband": FF132ItemData(
        code=68,
        str_id="acc_011_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Metal Armband": FF132ItemData(
        code=69,
        str_id="acc_011_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Metal Armband": FF132ItemData(
        code=70,
        str_id="acc_011_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Serenity Sachet": FF132ItemData(
        code=71,
        str_id="acc_012_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Serenity Sachet": FF132ItemData(
        code=72,
        str_id="acc_012_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Serenity Sachet": FF132ItemData(
        code=73,
        str_id="acc_012_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Star Pendant": FF132ItemData(
        code=74,
        str_id="acc_014_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Star Pendant": FF132ItemData(
        code=75,
        str_id="acc_014_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Star Pendant": FF132ItemData(
        code=76,
        str_id="acc_014_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Pearl Necklace": FF132ItemData(
        code=77,
        str_id="acc_015_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Pearl Necklace": FF132ItemData(
        code=78,
        str_id="acc_015_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Pearl Necklace": FF132ItemData(
        code=79,
        str_id="acc_015_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Warding Talisman": FF132ItemData(
        code=80,
        str_id="acc_016_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Warding Talisman": FF132ItemData(
        code=81,
        str_id="acc_016_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Warding Talisman": FF132ItemData(
        code=82,
        str_id="acc_016_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Pain Dampener": FF132ItemData(
        code=83,
        str_id="acc_017_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Pain Dampener": FF132ItemData(
        code=84,
        str_id="acc_017_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Pain Dampener": FF132ItemData(
        code=85,
        str_id="acc_017_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "White Cape": FF132ItemData(
        code=86,
        str_id="acc_018_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate White Cape": FF132ItemData(
        code=87,
        str_id="acc_018_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable White Cape": FF132ItemData(
        code=88,
        str_id="acc_018_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Obsidian Choker": FF132ItemData(
        code=89,
        str_id="acc_021_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Obsidian Choker": FF132ItemData(
        code=90,
        str_id="acc_021_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Obsidian Choker": FF132ItemData(
        code=91,
        str_id="acc_021_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Ribbon": FF132ItemData(
        code=92,
        str_id="acc_023_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Ribbon": FF132ItemData(
        code=93,
        str_id="acc_023_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Guardian Amulet": FF132ItemData(
        code=94,
        str_id="acc_025_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Guardian Amulet": FF132ItemData(
        code=95,
        str_id="acc_025_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Guardian Amulet": FF132ItemData(
        code=96,
        str_id="acc_025_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Auric Amulet": FF132ItemData(
        code=97,
        str_id="acc_026_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Auric Amulet": FF132ItemData(
        code=98,
        str_id="acc_026_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Auric Amulet": FF132ItemData(
        code=99,
        str_id="acc_026_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Watchman's Amulet": FF132ItemData(
        code=100,
        str_id="acc_027_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Watchman's Amulet": FF132ItemData(
        code=101,
        str_id="acc_027_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Watchman's Amulet": FF132ItemData(
        code=102,
        str_id="acc_027_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Hero's Amulet": FF132ItemData(
        code=103,
        str_id="acc_028_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Hero's Amulet": FF132ItemData(
        code=104,
        str_id="acc_028_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Hero's Amulet": FF132ItemData(
        code=105,
        str_id="acc_028_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Saint's Amulet": FF132ItemData(
        code=106,
        str_id="acc_029_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Saint's Amulet": FF132ItemData(
        code=107,
        str_id="acc_029_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Saint's Amulet": FF132ItemData(
        code=108,
        str_id="acc_029_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Hermes Sandals": FF132ItemData(
        code=109,
        str_id="acc_030_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Hermes Sandals": FF132ItemData(
        code=110,
        str_id="acc_030_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Hermes Sandals": FF132ItemData(
        code=111,
        str_id="acc_030_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Zealot's Amulet": FF132ItemData(
        code=112,
        str_id="acc_035_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Zealot's Amulet": FF132ItemData(
        code=113,
        str_id="acc_035_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Zealot's Amulet": FF132ItemData(
        code=114,
        str_id="acc_035_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Collector Catalog": FF132ItemData(
        code=115,
        str_id="acc_039_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Collector Catalog": FF132ItemData(
        code=116,
        str_id="acc_039_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Collector Catalog": FF132ItemData(
        code=117,
        str_id="acc_039_003",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Sniper's Eye": FF132ItemData(
        code=118,
        str_id="acc_055_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Sniper's Eye": FF132ItemData(
        code=119,
        str_id="acc_055_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Sniper's Eye": FF132ItemData(
        code=120,
        str_id="acc_055_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Twist Headband": FF132ItemData(
        code=121,
        str_id="acc_056_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Twist Headband": FF132ItemData(
        code=122,
        str_id="acc_056_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Twist Headband": FF132ItemData(
        code=123,
        str_id="acc_056_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Bloodguard": FF132ItemData(
        code=124,
        str_id="acc_057_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Bloodguard": FF132ItemData(
        code=125,
        str_id="acc_057_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Bloodguard": FF132ItemData(
        code=126,
        str_id="acc_057_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Hypnocrown": FF132ItemData(
        code=127,
        str_id="acc_058_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Hypnocrown": FF132ItemData(
        code=128,
        str_id="acc_058_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Hypnocrown": FF132ItemData(
        code=129,
        str_id="acc_058_002",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Grimoire Hat": FF132ItemData(
        code=130,
        str_id="acc_059_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Durable Grimoire Hat": FF132ItemData(
        code=131,
        str_id="acc_059_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Fire Aegis": FF132ItemData(
        code=132,
        str_id="acc_060_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Fire Aegis": FF132ItemData(
        code=133,
        str_id="acc_060_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Ice Aegis": FF132ItemData(
        code=134,
        str_id="acc_061_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Ice Aegis": FF132ItemData(
        code=135,
        str_id="acc_061_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Lightning Aegis": FF132ItemData(
        code=136,
        str_id="acc_062_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Lightning Aegis": FF132ItemData(
        code=137,
        str_id="acc_062_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Wind Aegis": FF132ItemData(
        code=138,
        str_id="acc_063_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Wind Aegis": FF132ItemData(
        code=139,
        str_id="acc_063_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Martyr's Badge": FF132ItemData(
        code=140,
        str_id="acc_064_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Martyr's Emblem": FF132ItemData(
        code=141,
        str_id="acc_065_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Berserker's Ruby": FF132ItemData(
        code=142,
        str_id="acc_066_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Blaster's Sapphire": FF132ItemData(
        code=143,
        str_id="acc_067_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Defender's Topaz": FF132ItemData(
        code=144,
        str_id="acc_068_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Impeder's Opal": FF132ItemData(
        code=145,
        str_id="acc_069_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Supporter's Amethyst": FF132ItemData(
        code=146,
        str_id="acc_070_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Healer's Emerald": FF132ItemData(
        code=147,
        str_id="acc_071_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Stiltzkin's Diary": FF132ItemData(
        code=148,
        str_id="acc_075_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Durable Stiltzkin's Diary": FF132ItemData(
        code=149,
        str_id="acc_075_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Diva's Microphone": FF132ItemData(
        code=150,
        str_id="acc_076_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Delicate Diva's Microphone": FF132ItemData(
        code=151,
        str_id="acc_076_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Diva's Headphones": FF132ItemData(
        code=152,
        str_id="acc_077_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Delicate Diva's Headphones": FF132ItemData(
        code=153,
        str_id="acc_077_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Goddess's Bangle": FF132ItemData(
        code=154,
        str_id="acc_078_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Delicate Goddess's Bangle": FF132ItemData(
        code=155,
        str_id="acc_078_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Goddess's Earring": FF132ItemData(
        code=156,
        str_id="acc_079_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Delicate Goddess's Earring": FF132ItemData(
        code=157,
        str_id="acc_079_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50,
        traits=["DLC"]
    ),
    "Genji Glove": FF132ItemData(
        code=158,
        str_id="acc_080_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Genji Glove": FF132ItemData(
        code=159,
        str_id="acc_080_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Genji Shield": FF132ItemData(
        code=160,
        str_id="acc_081_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Genji Shield": FF132ItemData(
        code=161,
        str_id="acc_081_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Lightning Cross": FF132ItemData(
        code=162,
        str_id="acc_082_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Sergeant's Badge": FF132ItemData(
        code=163,
        str_id="acc_083_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Genji Helm": FF132ItemData(
        code=164,
        str_id="acc_084_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Delicate Genji Helm": FF132ItemData(
        code=165,
        str_id="acc_084_001",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Bloody Medallion": FF132ItemData(
        code=166,
        str_id="acc_085_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Colonel's Glasses": FF132ItemData(
        code=167,
        str_id="acc_086_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Snow's Bandanna": FF132ItemData(
        code=168,
        str_id="acc_087_000",
        classification=ItemClassification.filler,
        category="Accessory",
        weight=50
    ),
    "Gysahl Greens": FF132ItemData(
        code=169,
        str_id="cc_gysahl",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Casino Ticket": FF132ItemData(
        code=170,
        str_id="cs_chip_00",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino", "CasinoCoins"]
    ),
    "Gold Casino Ticket": FF132ItemData(
        code=171,
        str_id="cs_chip_01",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino", "CasinoCoins"]
    ),
    "Platinum Casino Ticket": FF132ItemData(
        code=172,
        str_id="cs_chip_02",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino", "CasinoCoins"]
    ),
    "Chocoboost": FF132ItemData(
        code=173,
        str_id="cs_cond_00",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino"]
    ),
    "Chocobull": FF132ItemData(
        code=174,
        str_id="cs_cond_01",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino"]
    ),
    "Shuffle": FF132ItemData(
        code=175,
        str_id="cs_race_00",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino"]
    ),
    "Shuffle (Common)": FF132ItemData(
        code=176,
        str_id="cs_race_01",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino"]
    ),
    "Shuffle (Graded)": FF132ItemData(
        code=177,
        str_id="cs_race_02",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600,
        traits=["Casino"]
    ),
    "Lucky Clover": FF132ItemData(
        code=178,
        str_id="e003",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Tropical Tree": FF132ItemData(
        code=179,
        str_id="e004",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Single Horn": FF132ItemData(
        code=180,
        str_id="e010",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Antler": FF132ItemData(
        code=181,
        str_id="e011",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Shooting Star": FF132ItemData(
        code=182,
        str_id="e013",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Cute Heart": FF132ItemData(
        code=183,
        str_id="e014",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Halo": FF132ItemData(
        code=184,
        str_id="e015",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Zwerg Ring": FF132ItemData(
        code=185,
        str_id="e016",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Light Bulb": FF132ItemData(
        code=186,
        str_id="e019",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Cie'th Wing": FF132ItemData(
        code=187,
        str_id="e023",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Moogle Wing": FF132ItemData(
        code=188,
        str_id="e024",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Coronet": FF132ItemData(
        code=189,
        str_id="e026",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crown": FF132ItemData(
        code=190,
        str_id="e027",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Train Conductor Cap": FF132ItemData(
        code=191,
        str_id="e030",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Train Conductor Beret": FF132ItemData(
        code=192,
        str_id="e031",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Wizard's Hat": FF132ItemData(
        code=193,
        str_id="e032",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Academic's Hat": FF132ItemData(
        code=194,
        str_id="e033",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Chet's Hat": FF132ItemData(
        code=195,
        str_id="e034",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Bunny Ears": FF132ItemData(
        code=196,
        str_id="e037",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Onion Knight's Helm": FF132ItemData(
        code=197,
        str_id="e038",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Anchor": FF132ItemData(
        code=198,
        str_id="e039",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Tonberry's Lantern": FF132ItemData(
        code=199,
        str_id="e041",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Summoner's Mask": FF132ItemData(
        code=200,
        str_id="e042",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Ripe Apple": FF132ItemData(
        code=201,
        str_id="e043",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pumpkin Head": FF132ItemData(
        code=202,
        str_id="e044",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Rose": FF132ItemData(
        code=203,
        str_id="e046",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Tear": FF132ItemData(
        code=204,
        str_id="e047",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Heart": FF132ItemData(
        code=205,
        str_id="e048",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Feather": FF132ItemData(
        code=206,
        str_id="e049",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Petal": FF132ItemData(
        code=207,
        str_id="e050",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Apple": FF132ItemData(
        code=208,
        str_id="e051",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crystal Star": FF132ItemData(
        code=209,
        str_id="e052",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Musical Bell": FF132ItemData(
        code=210,
        str_id="e053",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mark of the l'Cie": FF132ItemData(
        code=211,
        str_id="e060",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mark of Lindzei": FF132ItemData(
        code=212,
        str_id="e061",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mark of Etro": FF132ItemData(
        code=213,
        str_id="e062",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Rangda Crst": FF132ItemData(
        code=214,
        str_id="e065",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Leyak Crest": FF132ItemData(
        code=215,
        str_id="e066",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Behemoth Crest": FF132ItemData(
        code=216,
        str_id="e067",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Canned Sheep Logo": FF132ItemData(
        code=217,
        str_id="e068",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Canned Coyo Logo": FF132ItemData(
        code=218,
        str_id="e069",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Dajh's Patch": FF132ItemData(
        code=219,
        str_id="e070",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Unicorn Mart Logo": FF132ItemData(
        code=220,
        str_id="e072",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Stormy Motors Logo": FF132ItemData(
        code=221,
        str_id="e073",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Flower Pattern": FF132ItemData(
        code=222,
        str_id="e074",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Frying Pan": FF132ItemData(
        code=223,
        str_id="e078",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Grudge Knife": FF132ItemData(
        code=224,
        str_id="e079",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Staff of Judgment": FF132ItemData(
        code=225,
        str_id="e080",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mog's Clock": FF132ItemData(
        code=226,
        str_id="e081",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Fragment Crystal": FF132ItemData(
        code=227,
        str_id="e083",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Cactuar Figurine": FF132ItemData(
        code=228,
        str_id="e090",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Cute Cactuar Figurine": FF132ItemData(
        code=229,
        str_id="e091",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Carbuncle Figurine": FF132ItemData(
        code=230,
        str_id="e092",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mog Figurine": FF132ItemData(
        code=231,
        str_id="e093",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mini Flan Figurine": FF132ItemData(
        code=232,
        str_id="e094",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Tonberry Figurine": FF132ItemData(
        code=233,
        str_id="e096",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Wooly Sheep Figurine": FF132ItemData(
        code=234,
        str_id="e097",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro": FF132ItemData(
        code=235,
        str_id="e098",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Bandaid": FF132ItemData(
        code=236,
        str_id="e103",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Caius's Sword": FF132ItemData(
        code=237,
        str_id="e107",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Serah Mask": FF132ItemData(
        code=238,
        str_id="e108",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Lightning Mask": FF132ItemData(
        code=239,
        str_id="e109",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mog Mask": FF132ItemData(
        code=240,
        str_id="e110",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Retro Serah Mask": FF132ItemData(
        code=241,
        str_id="e111",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Retro Lightning Mask": FF132ItemData(
        code=242,
        str_id="e112",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Retro Mog Mask": FF132ItemData(
        code=243,
        str_id="e113",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Flower": FF132ItemData(
        code=244,
        str_id="e200",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink Flower": FF132ItemData(
        code=245,
        str_id="e201",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "White Flower": FF132ItemData(
        code=246,
        str_id="e202",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Purple Flower": FF132ItemData(
        code=247,
        str_id="e203",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "White Tree": FF132ItemData(
        code=248,
        str_id="e204",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Suspicious Mushroom": FF132ItemData(
        code=249,
        str_id="e205",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Toxic Mushroom": FF132ItemData(
        code=250,
        str_id="e206",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Butterfly": FF132ItemData(
        code=251,
        str_id="e207",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Yellow Butterfly": FF132ItemData(
        code=252,
        str_id="e208",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Windup Key": FF132ItemData(
        code=253,
        str_id="e209",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Aqua Ribbon": FF132ItemData(
        code=254,
        str_id="e210",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink Ribbon": FF132ItemData(
        code=255,
        str_id="e211",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Gear": FF132ItemData(
        code=256,
        str_id="e212",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Chocobo Figurine": FF132ItemData(
        code=257,
        str_id="e213",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Chocobo Figurine": FF132ItemData(
        code=258,
        str_id="e214",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Purple Chocobo Figurine": FF132ItemData(
        code=259,
        str_id="e215",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "White Chocobo Figurine": FF132ItemData(
        code=260,
        str_id="e216",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Black Chocobo Figurine": FF132ItemData(
        code=261,
        str_id="e217",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Chocobo Figurine": FF132ItemData(
        code=262,
        str_id="e218",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Chocobo Figurine": FF132ItemData(
        code=263,
        str_id="e219",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Youthful Parasol": FF132ItemData(
        code=264,
        str_id="e220",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Sentimental Parasol": FF132ItemData(
        code=265,
        str_id="e221",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Propeller": FF132ItemData(
        code=266,
        str_id="e222",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Propeller": FF132ItemData(
        code=267,
        str_id="e223",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Moogle Bobble": FF132ItemData(
        code=268,
        str_id="e224",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Aqua Fairy Wings": FF132ItemData(
        code=269,
        str_id="e226",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Snowy Fairy Wings": FF132ItemData(
        code=270,
        str_id="e227",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Orange Newsboy Cap": FF132ItemData(
        code=271,
        str_id="e228",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink Newsboy Cap": FF132ItemData(
        code=272,
        str_id="e229",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Silk Hat": FF132ItemData(
        code=273,
        str_id="e230",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Sky Blue Silk Hat": FF132ItemData(
        code=274,
        str_id="e231",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Mage's Chapeau": FF132ItemData(
        code=275,
        str_id="e232",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink Party Hat": FF132ItemData(
        code=276,
        str_id="e233",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Party Hat": FF132ItemData(
        code=277,
        str_id="e234",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Tranquil Headdress": FF132ItemData(
        code=278,
        str_id="e235",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Whimsical Headdress": FF132ItemData(
        code=279,
        str_id="e236",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Strawberry Ice Cream": FF132ItemData(
        code=280,
        str_id="e237",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Rum Raisin Ice Cream": FF132ItemData(
        code=281,
        str_id="e238",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Yellow Bow Tie": FF132ItemData(
        code=282,
        str_id="e239",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Orange Bow Tie": FF132ItemData(
        code=283,
        str_id="e240",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Yellow-Rimmed Glasses": FF132ItemData(
        code=284,
        str_id="e241",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink-Rimmed Glasses": FF132ItemData(
        code=285,
        str_id="e242",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Shades": FF132ItemData(
        code=286,
        str_id="e243",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Violet Shades": FF132ItemData(
        code=287,
        str_id="e244",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Masquerade Mask": FF132ItemData(
        code=288,
        str_id="e245",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Carnival Mask": FF132ItemData(
        code=289,
        str_id="e246",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "White Bushy Mustache": FF132ItemData(
        code=290,
        str_id="e247",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Brown Bushy Mustache": FF132ItemData(
        code=291,
        str_id="e248",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Lebreau's Black Tattoo": FF132ItemData(
        code=292,
        str_id="e251",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Lebreau's Olive Tattoo": FF132ItemData(
        code=293,
        str_id="e252",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gadot's Black Emblem": FF132ItemData(
        code=294,
        str_id="e253",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gadot's Blue Emblem": FF132ItemData(
        code=295,
        str_id="e254",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Black Tattoo": FF132ItemData(
        code=296,
        str_id="e255",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink Tattoo": FF132ItemData(
        code=297,
        str_id="e256",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Sky Blue NORA Symbol": FF132ItemData(
        code=298,
        str_id="e257",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Green NORA Symbol": FF132ItemData(
        code=299,
        str_id="e258",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Feather Hairpin": FF132ItemData(
        code=300,
        str_id="e259",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Dusk Feather Hairpin": FF132ItemData(
        code=301,
        str_id="e260",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Long Gui Backpack": FF132ItemData(
        code=302,
        str_id="e261",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Sahagin Hide Backpack": FF132ItemData(
        code=303,
        str_id="e262",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Beacon": FF132ItemData(
        code=304,
        str_id="e263",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Beacon": FF132ItemData(
        code=305,
        str_id="e264",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Guard's Ravager Badge": FF132ItemData(
        code=306,
        str_id="e265",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Commando Badge": FF132ItemData(
        code=307,
        str_id="e266",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Guard's Medic Badge": FF132ItemData(
        code=308,
        str_id="e267",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Pilot's Badge": FF132ItemData(
        code=309,
        str_id="e268",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Orange Pilot's Badge": FF132ItemData(
        code=310,
        str_id="e269",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Green Pilot's Badge": FF132ItemData(
        code=311,
        str_id="e270",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue PSICOM Spaulders": FF132ItemData(
        code=312,
        str_id="e271",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red PSICOM Spaulders": FF132ItemData(
        code=313,
        str_id="e272",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Green PSICOM Spaulders": FF132ItemData(
        code=314,
        str_id="e273",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Medal": FF132ItemData(
        code=315,
        str_id="e274",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Bronze Medal": FF132ItemData(
        code=316,
        str_id="e275",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Chocobo Chick": FF132ItemData(
        code=317,
        str_id="e278",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Chocobo Chick": FF132ItemData(
        code=318,
        str_id="e279",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Purple Chocobo Chick": FF132ItemData(
        code=319,
        str_id="e280",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "White Chocobo Chick": FF132ItemData(
        code=320,
        str_id="e281",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Black Chocobo Chick": FF132ItemData(
        code=321,
        str_id="e282",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Chocobo Chick": FF132ItemData(
        code=322,
        str_id="e283",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Chocobo Chick": FF132ItemData(
        code=323,
        str_id="e284",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & Red Chick": FF132ItemData(
        code=324,
        str_id="e285",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & Blue Chick": FF132ItemData(
        code=325,
        str_id="e286",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & Purple Chick": FF132ItemData(
        code=326,
        str_id="e287",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & White Chick": FF132ItemData(
        code=327,
        str_id="e288",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & Black Chick": FF132ItemData(
        code=328,
        str_id="e289",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & Silver Chick": FF132ItemData(
        code=329,
        str_id="e290",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Afro & Gold Chick": FF132ItemData(
        code=330,
        str_id="e291",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Padlock": FF132ItemData(
        code=331,
        str_id="e292",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Long Gui's Shell": FF132ItemData(
        code=332,
        str_id="e293",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "White Guitar": FF132ItemData(
        code=333,
        str_id="e294",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Blue Guitar": FF132ItemData(
        code=334,
        str_id="e295",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Lower Rank Insignia": FF132ItemData(
        code=335,
        str_id="e296",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "PSICOM Lapel Pin": FF132ItemData(
        code=336,
        str_id="e297",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Brooch": FF132ItemData(
        code=337,
        str_id="e298",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Golden Flower": FF132ItemData(
        code=338,
        str_id="e301",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Crimson Flower": FF132ItemData(
        code=339,
        str_id="e302",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Festive Tree": FF132ItemData(
        code=340,
        str_id="e303",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Delicious Mushroom": FF132ItemData(
        code=341,
        str_id="e304",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Orange Butterfly": FF132ItemData(
        code=342,
        str_id="e305",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Windup Key": FF132ItemData(
        code=343,
        str_id="e306",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Yellow Ribbon": FF132ItemData(
        code=344,
        str_id="e307",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Gear": FF132ItemData(
        code=345,
        str_id="e308",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Chocobo Figurine": FF132ItemData(
        code=346,
        str_id="e309",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Summery Parasol": FF132ItemData(
        code=347,
        str_id="e310",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Yellow Propeller": FF132ItemData(
        code=348,
        str_id="e311",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pink Moogle Bobble": FF132ItemData(
        code=349,
        str_id="e312",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Fairy Wings": FF132ItemData(
        code=350,
        str_id="e313",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Sky Blue Newsboy Cap": FF132ItemData(
        code=351,
        str_id="e314",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silk Hat": FF132ItemData(
        code=352,
        str_id="e315",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Mage's Chapeau": FF132ItemData(
        code=353,
        str_id="e316",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Party Hat": FF132ItemData(
        code=354,
        str_id="e317",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Headdress of Courage": FF132ItemData(
        code=355,
        str_id="e318",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Mint Chip Ice Cream": FF132ItemData(
        code=356,
        str_id="e319",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Red Bow Tie": FF132ItemData(
        code=357,
        str_id="e320",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Black-Rimmed Glasses": FF132ItemData(
        code=358,
        str_id="e321",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Vacationer's Shades": FF132ItemData(
        code=359,
        str_id="e322",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Queen's Mask": FF132ItemData(
        code=360,
        str_id="e323",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Bushy Mustache": FF132ItemData(
        code=361,
        str_id="e324",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Lebreau's Violet Tattoo": FF132ItemData(
        code=362,
        str_id="e326",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gadot's Red Emblem": FF132ItemData(
        code=363,
        str_id="e327",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Tattoo": FF132ItemData(
        code=364,
        str_id="e328",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "NORA Symbol": FF132ItemData(
        code=365,
        str_id="e329",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Chocobo Feather Pin": FF132ItemData(
        code=366,
        str_id="e330",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Dragon Hide Backpack": FF132ItemData(
        code=367,
        str_id="e331",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Orange Beacon": FF132ItemData(
        code=368,
        str_id="e332",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Guardian Corps Badge": FF132ItemData(
        code=369,
        str_id="e333",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Pilot's Badge": FF132ItemData(
        code=370,
        str_id="e334",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver PSICOM Spaulders": FF132ItemData(
        code=371,
        str_id="e335",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Medal": FF132ItemData(
        code=372,
        str_id="e336",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Chocobo Chick": FF132ItemData(
        code=373,
        str_id="e338",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Yellow Chick in Afro": FF132ItemData(
        code=374,
        str_id="e339",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gold Padlock": FF132ItemData(
        code=375,
        str_id="e340",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Adamantoise Shell": FF132ItemData(
        code=376,
        str_id="e341",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Electric Guitar": FF132ItemData(
        code=377,
        str_id="e342",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Upper Rank Insignia": FF132ItemData(
        code=378,
        str_id="e343",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "PSICOM Officer Pin": FF132ItemData(
        code=379,
        str_id="e344",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Silver Brooch": FF132ItemData(
        code=380,
        str_id="e345",
        classification=ItemClassification.filler,
        category="Adornment",
        weight=50
    ),
    "Gogmagog Fragment Alpha": FF132ItemData(
        code=381,
        str_id="frg_cmn_hmaa001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Event", "Bodhum3", "frgmb"]
    ),
    "Gogmagog Fragment Beta": FF132ItemData(
        code=382,
        str_id="frg_cmn_hmaa002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Event", "Bodhum3", "frgmb"]
    ),
    "Hope's Message": FF132ItemData(
        code=383,
        str_id="frg_cmn_hmha001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Noel's Message": FF132ItemData(
        code=384,
        str_id="frg_cmn_hmha002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Serah's Message": FF132ItemData(
        code=385,
        str_id="frg_cmn_hmha003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Atlas Fragment": FF132ItemData(
        code=386,
        str_id="frg_cmn_bjaa001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb", "Bresha5"]
    ),
    "Delicate Crystal": FF132ItemData(
        code=387,
        str_id="frg_pzl_bjaa001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Bresha5", "frgmw"]
    ),
    "White Hole Gem": FF132ItemData(
        code=388,
        str_id="frg_cmn_clza001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Crimson Crystal": FF132ItemData(
        code=389,
        str_id="frg_cmn_gdza003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "GDChoco"]
    ),
    "Azure Crystal": FF132ItemData(
        code=390,
        str_id="frg_cmn_gdza004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "GDChoco"]
    ),
    "Forest Crystal": FF132ItemData(
        code=391,
        str_id="frg_cmn_gdza005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "GDChoco"]
    ),
    "Amber Crystal": FF132ItemData(
        code=392,
        str_id="frg_cmn_gdza006",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "GDChoco"]
    ),
    "Violet Crystal": FF132ItemData(
        code=393,
        str_id="frg_cmn_gdza007",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "GDChoco"]
    ),
    "Proto Fal'Cie Adam Fragment": FF132ItemData(
        code=394,
        str_id="frg_cmn_gtca001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb"]
    ),
    "Graviton Core Alpha": FF132ItemData(
        code=395,
        str_id="frg_cmn_gvtn001",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment", "Bodhum3"]
    ),
    "Graviton Core Beta": FF132ItemData(
        code=396,
        str_id="frg_cmn_gvtn002",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment", "Bresha5"]
    ),
    "Graviton Core Gamma": FF132ItemData(
        code=397,
        str_id="frg_cmn_gvtn003",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment", "Oerba200"]
    ),
    "Graviton Core Delta": FF132ItemData(
        code=398,
        str_id="frg_cmn_gvtn004",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment"]
    ),
    "Graviton Core Epsilon": FF132ItemData(
        code=399,
        str_id="frg_cmn_gvtn005",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment", "Yaschas"]
    ),
    "Graviton Core Zeta": FF132ItemData(
        code=400,
        str_id="frg_cmn_gvtn006",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment"]
    ),
    "Graviton Core Eta": FF132ItemData(
        code=401,
        str_id="frg_cmn_gvtn007",
        classification=ItemClassification.progression,
        category="Graviton",
        traits=["Graviton", "Fragment"]
    ),
    "Pathos Jewel": FF132ItemData(
        code=402,
        str_id="frg_cmn_gyaa001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Yaschas10"]
    ),
    "Vanille's Fruit": FF132ItemData(
        code=403,
        str_id="frg_cmn_hpaa001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Fang's Crown": FF132ItemData(
        code=404,
        str_id="frg_cmn_hpaa002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: A Giant Mistake": FF132ItemData(
        code=405,
        str_id="frg_cmn_pdxe001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: Vanille's Truth": FF132ItemData(
        code=406,
        str_id="frg_cmn_pdxe002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: Mog's Marvelous Flan Plan": FF132ItemData(
        code=407,
        str_id="frg_cmn_pdxe003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: Test Subjects": FF132ItemData(
        code=408,
        str_id="frg_cmn_pdxe004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: The Future Is Hope": FF132ItemData(
        code=409,
        str_id="frg_cmn_pdxe005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: Beneath a Timeless Sky": FF132ItemData(
        code=410,
        str_id="frg_cmn_pdxe006",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: Heir to Chaos": FF132ItemData(
        code=411,
        str_id="frg_cmn_pdxe007",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Transcript: Fate and Freedom": FF132ItemData(
        code=412,
        str_id="frg_cmn_pdxe008",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Mutantomato Fragment": FF132ItemData(
        code=413,
        str_id="frg_cmn_snda002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb", "Sunleth300"]
    ),
    "Lapis Lazuli": FF132ItemData(
        code=414,
        str_id="frg_cmn_snea001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Heliodor Ore": FF132ItemData(
        code=415,
        str_id="frg_cmn_snea002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Carnelian": FF132ItemData(
        code=416,
        str_id="frg_cmn_snea003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Celestine": FF132ItemData(
        code=417,
        str_id="frg_cmn_snea004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Cosmo Aura": FF132ItemData(
        code=418,
        str_id="frg_cmn_snea005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Miniflan Fragment": FF132ItemData(
        code=419,
        str_id="frg_cmn_snea006",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb"]
    ),
    "Etro's Sorrow": FF132ItemData(
        code=420,
        str_id="frg_cmn_spza001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Pulse's Resolution": FF132ItemData(
        code=421,
        str_id="frg_cmn_spza002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Lindzei's Desire": FF132ItemData(
        code=422,
        str_id="frg_cmn_spza003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Mwynn's Tenderness": FF132ItemData(
        code=423,
        str_id="frg_cmn_spza004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Bhunivelze's Sleep": FF132ItemData(
        code=424,
        str_id="frg_cmn_spza005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Baxter's Last Light": FF132ItemData(
        code=425,
        str_id="frg_cmn_vpba001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Event", "frgvp"]
    ),
    "Torreno's Last Light": FF132ItemData(
        code=426,
        str_id="frg_cmn_vpca001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Event", "frgvp"]
    ),
    "Falcon's Last Light": FF132ItemData(
        code=427,
        str_id="frg_cmn_vpca005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgvp"]
    ),
    "Aloeidai Fragment": FF132ItemData(
        code=428,
        str_id="frg_cmn_gyaa003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb", "Yaschas10"]
    ),
    "Travel Guide: Bresha Ruins": FF132ItemData(
        code=429,
        str_id="frg_cmn_acea001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: New Bodhum": FF132ItemData(
        code=430,
        str_id="frg_cmn_acea002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Yaschas Massif": FF132ItemData(
        code=431,
        str_id="frg_cmn_acea003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Oerba": FF132ItemData(
        code=432,
        str_id="frg_cmn_acea004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Sunleth Waterscape": FF132ItemData(
        code=433,
        str_id="frg_cmn_acea005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Academia": FF132ItemData(
        code=434,
        str_id="frg_cmn_acea006",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Augusta Tower": FF132ItemData(
        code=435,
        str_id="frg_cmn_acea007",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Vile Peaks": FF132ItemData(
        code=436,
        str_id="frg_cmn_acea008",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: Archylte Steppe": FF132ItemData(
        code=437,
        str_id="frg_cmn_acea009",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Travel Guide: A Dying World": FF132ItemData(
        code=438,
        str_id="frg_cmn_acea010",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "TravelGuide"]
    ),
    "Academic Rank: Paradox Professor": FF132ItemData(
        code=439,
        str_id="frg_cmn_acea011",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgac"]
    ),
    "Zenobia Fragment": FF132ItemData(
        code=440,
        str_id="frg_cmn_acea012",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Event", "frgmb"]
    ),
    "Amethyst and Luvulite Fragment": FF132ItemData(
        code=441,
        str_id="frg_cmn_acfa001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb"]
    ),
    "Paradox Scope": FF132ItemData(
        code=442,
        str_id="frg_cmn_acfa002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Gogmagog Fragment Gamma": FF132ItemData(
        code=443,
        str_id="frg_cmn_ddha001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "frgmb"]
    ),
    "Ultima Brand": FF132ItemData(
        code=444,
        str_id="frg_cmn_ddha002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Omega Brand": FF132ItemData(
        code=445,
        str_id="frg_cmn_ddha003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Chaos Brand": FF132ItemData(
        code=446,
        str_id="frg_cmn_ddha004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Extraordinary Egg": FF132ItemData(
        code=447,
        str_id="frg_cmn_snda003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Sunleth300"]
    ),
    "Lucky Coin": FF132ItemData(
        code=448,
        str_id="frg_cmn_csza001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Priceless Gift": FF132ItemData(
        code=449,
        str_id="key_casino_prz",
        classification=ItemClassification.progression,
        category="Key|Fragment",
        traits=["Fragment"]
    ),
    "Chocochick Down": FF132ItemData(
        code=450,
        str_id="frg_cmn_csza003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment"]
    ),
    "Chaos Crystal": FF132ItemData(
        code=451,
        str_id="key_chaos_cly",
        classification=ItemClassification.progression,
        category="Key|Fragment",
        traits=["Fragment"]
    ),
    "Setzer's Dice": FF132ItemData(
        code=452,
        str_id="key_casino_dice",
        classification=ItemClassification.progression,
        category="Key|Fragment",
        traits=["Fragment"]
    ),
    "Giant Egg": FF132ItemData(
        code=453,
        str_id="frg_cmn_gwca001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba200"]
    ),
    "Time's Stardust": FF132ItemData(
        code=454,
        str_id="frg_pzl_gwca001",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba200", "frgmw"]
    ),
    "Time's Shell": FF132ItemData(
        code=455,
        str_id="frg_pzl_gwca002",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba200", "frgmw"]
    ),
    "Time's Coral": FF132ItemData(
        code=456,
        str_id="frg_pzl_gwca003",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba200", "frgmw"]
    ),
    "Spinning Moonstone": FF132ItemData(
        code=457,
        str_id="frg_pzl_gwca004",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Sparkling Runestone": FF132ItemData(
        code=458,
        str_id="frg_pzl_gwca005",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Astonishing Limestone": FF132ItemData(
        code=459,
        str_id="frg_pzl_gwca006",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Thrilling Milestone": FF132ItemData(
        code=460,
        str_id="frg_pzl_gwca007",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Lovely Starstone": FF132ItemData(
        code=461,
        str_id="frg_pzl_gwca008",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Bubbly Stone": FF132ItemData(
        code=462,
        str_id="frg_pzl_gwca009",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Scorching Firestone": FF132ItemData(
        code=463,
        str_id="frg_pzl_gwca010",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Dewy Bloodstone": FF132ItemData(
        code=464,
        str_id="frg_pzl_gwca011",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Mossy Rosetta Stone": FF132ItemData(
        code=465,
        str_id="frg_pzl_gwca012",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba300", "frgmw"]
    ),
    "Bittersweet Chiffon": FF132ItemData(
        code=466,
        str_id="frg_pzl_gwca013",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Tremulous Muffin": FF132ItemData(
        code=467,
        str_id="frg_pzl_gwca014",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Beloved Cinnamon": FF132ItemData(
        code=468,
        str_id="frg_pzl_gwca015",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Selfish Pancake": FF132ItemData(
        code=469,
        str_id="frg_pzl_gwca016",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Farewell Madeleine": FF132ItemData(
        code=470,
        str_id="frg_pzl_gwca017",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Teatime Mont Blanc": FF132ItemData(
        code=471,
        str_id="frg_pzl_gwca018",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Dishonest Mille-feuille": FF132ItemData(
        code=472,
        str_id="frg_pzl_gwca019",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Pink Parfait": FF132ItemData(
        code=473,
        str_id="frg_pzl_gwca020",
        classification=ItemClassification.progression,
        category="Fragment",
        traits=["Fragment", "Oerba400", "frgmw"]
    ),
    "Antidote": FF132ItemData(
        code=474,
        str_id="it_antidote",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Elixir": FF132ItemData(
        code=475,
        str_id="it_elixir",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Holy Water": FF132ItemData(
        code=476,
        str_id="it_holywater",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Wound Potion": FF132ItemData(
        code=477,
        str_id="it_hpotion",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Librascope": FF132ItemData(
        code=478,
        str_id="it_libra",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Phoenix Blood": FF132ItemData(
        code=479,
        str_id="it_phenxbl",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Phoenix Down": FF132ItemData(
        code=480,
        str_id="it_phenxtal",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Potion": FF132ItemData(
        code=481,
        str_id="it_potion",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Painkiller": FF132ItemData(
        code=482,
        str_id="it_sedative",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Mallet": FF132ItemData(
        code=483,
        str_id="it_tonkati",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Unicorn Horn": FF132ItemData(
        code=484,
        str_id="it_unico",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Remedy": FF132ItemData(
        code=485,
        str_id="it_universal",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Wax": FF132ItemData(
        code=486,
        str_id="it_wax",
        classification=ItemClassification.filler,
        category="Item",
        weight=12600
    ),
    "Supply Sphere Access Code": FF132ItemData(
        code=487,
        str_id="key_a_code",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Personal Notes": FF132ItemData(
        code=488,
        str_id="key_a_secret",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Access Key 13": FF132ItemData(
        code=489,
        str_id="key_access_13",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey", "AugustaKey"]
    ),
    "Access Key 50": FF132ItemData(
        code=490,
        str_id="key_access_50",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey", "AugustaKey"]
    ),
    "Academy Communicator": FF132ItemData(
        code=491,
        str_id="key_acdmycom",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Behemoth Fang": FF132ItemData(
        code=492,
        str_id="key_behi_fang",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Terrorists' Mark": FF132ItemData(
        code=493,
        str_id="key_black_flw",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Onyx Crystal": FF132ItemData(
        code=494,
        str_id="key_black_ystn",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Capsule": FF132ItemData(
        code=495,
        str_id="key_c_tab",
        classification=ItemClassification.progression,
        category="Key",
        duplicate_amount=2,
        traits=["SideKey"]
    ),
    "Bulb of Hope": FF132ItemData(
        code=496,
        str_id="key_common_art",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Commander's Report": FF132ItemData(
        code=497,
        str_id="key_f_colonel",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Recording Device": FF132ItemData(
        code=498,
        str_id="key_f_kioku",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Medical Kit": FF132ItemData(
        code=499,
        str_id="key_f_kit",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Service Manual": FF132ItemData(
        code=500,
        str_id="key_f_manual",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "My Buddy's Message": FF132ItemData(
        code=501,
        str_id="key_f_message",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Technician's Note": FF132ItemData(
        code=502,
        str_id="key_f_proof",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Fruit of Fenrir": FF132ItemData(
        code=503,
        str_id="key_fenr_flw",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Fortune Medal": FF132ItemData(
        code=504,
        str_id="key_fortune",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey", "DLC"]
    ),
    "Rough Wool": FF132ItemData(
        code=505,
        str_id="key_gowa_wool",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Emerald Crystal": FF132ItemData(
        code=506,
        str_id="key_green_ystn",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Old Device": FF132ItemData(
        code=507,
        str_id="key_kansoku",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Lightning's Knife": FF132ItemData(
        code=508,
        str_id="key_l_knife",
        classification=ItemClassification.progression,
        category="Key",
        traits=["Event"]
    ),
    "Holding Cell Key": FF132ItemData(
        code=509,
        str_id="key_lockjail",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Army Comm Device": FF132ItemData(
        code=510,
        str_id="key_lostcom",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Tablet of Paddra": FF132ItemData(
        code=511,
        str_id="key_miss_art",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Outdoor Watch": FF132ItemData(
        code=512,
        str_id="key_miss_watch",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Fluffy Wool": FF132ItemData(
        code=513,
        str_id="key_moko_wool",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Monster Analysis Report": FF132ItemData(
        code=514,
        str_id="key_mon_data",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Thick Wool": FF132ItemData(
        code=515,
        str_id="key_nuku_wool",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Picture Frame": FF132ItemData(
        code=516,
        str_id="key_osonae",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Paradox Agent Type A": FF132ItemData(
        code=517,
        str_id="key_para50f",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Paradox Agent Type B": FF132ItemData(
        code=518,
        str_id="key_para52f",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Paradox Agent Type C": FF132ItemData(
        code=519,
        str_id="key_paraxxf",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Sealed Tablet": FF132ItemData(
        code=520,
        str_id="key_rem_ring",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Snow's Necklace": FF132ItemData(
        code=521,
        str_id="key_s_neck",
        classification=ItemClassification.progression,
        category="Key",
        traits=["Event"]
    ),
    "Old Battery": FF132ItemData(
        code=522,
        str_id="key_search_pow",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Thorne's Information": FF132ItemData(
        code=523,
        str_id="key_sone_info",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Toilet Paper Coupon": FF132ItemData(
        code=524,
        str_id="key_tissue",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Progressive Mog Level": FF132ItemData(
        code=525,
        str_id="key_mog_level",
        classification=ItemClassification.progression,
        category="Key",
        duplicate_amount=3,
        traits=["MogLevel"]
    ),
    "Progressive Shop Level": FF132ItemData(
        code=526,
        str_id="key_shop_level",
        classification=ItemClassification.progression,
        category="Key",
        duplicate_amount=11,
        traits=["ShopLevel"]
    ),
    "Weapon Material": FF132ItemData(
        code=527,
        str_id="key_wep_sozai",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Ivory Crystal": FF132ItemData(
        code=528,
        str_id="key_white_ystn",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Wedding Jewelry": FF132ItemData(
        code=529,
        str_id="key_y_baggage",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Comm Device": FF132ItemData(
        code=530,
        str_id="key_y_diary",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Silver Petal": FF132ItemData(
        code=531,
        str_id="key_yukimi",
        classification=ItemClassification.progression,
        category="Key",
        traits=["SideKey"]
    ),
    "Potent Droplet": FF132ItemData(
        code=532,
        str_id="material_a000",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Sliver": FF132ItemData(
        code=533,
        str_id="material_a001",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Orb": FF132ItemData(
        code=534,
        str_id="material_a002",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Essence": FF132ItemData(
        code=535,
        str_id="material_a003",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Crystal": FF132ItemData(
        code=536,
        str_id="material_a004",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Droplet": FF132ItemData(
        code=537,
        str_id="material_a005",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Sliver": FF132ItemData(
        code=538,
        str_id="material_a006",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Orb": FF132ItemData(
        code=539,
        str_id="material_a007",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Essence": FF132ItemData(
        code=540,
        str_id="material_a008",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Crystal": FF132ItemData(
        code=541,
        str_id="material_a009",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Droplet": FF132ItemData(
        code=542,
        str_id="material_a010",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Sliver": FF132ItemData(
        code=543,
        str_id="material_a011",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Orb": FF132ItemData(
        code=544,
        str_id="material_a012",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Essence": FF132ItemData(
        code=545,
        str_id="material_a013",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Crystal": FF132ItemData(
        code=546,
        str_id="material_a014",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Droplet": FF132ItemData(
        code=547,
        str_id="material_a015",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Sliver": FF132ItemData(
        code=548,
        str_id="material_a016",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Orb": FF132ItemData(
        code=549,
        str_id="material_a017",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Essence": FF132ItemData(
        code=550,
        str_id="material_a018",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Crystal": FF132ItemData(
        code=551,
        str_id="material_a019",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Bolt": FF132ItemData(
        code=552,
        str_id="material_a020",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Chip": FF132ItemData(
        code=553,
        str_id="material_a021",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Engine": FF132ItemData(
        code=554,
        str_id="material_a022",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Booster": FF132ItemData(
        code=555,
        str_id="material_a023",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Power Generator": FF132ItemData(
        code=556,
        str_id="material_a024",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Bolt": FF132ItemData(
        code=557,
        str_id="material_a025",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Chip": FF132ItemData(
        code=558,
        str_id="material_a026",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Engine": FF132ItemData(
        code=559,
        str_id="material_a027",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Booster": FF132ItemData(
        code=560,
        str_id="material_a028",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mana Generator": FF132ItemData(
        code=561,
        str_id="material_a029",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Bolt": FF132ItemData(
        code=562,
        str_id="material_a030",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Chip": FF132ItemData(
        code=563,
        str_id="material_a031",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Engine": FF132ItemData(
        code=564,
        str_id="material_a032",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Booster": FF132ItemData(
        code=565,
        str_id="material_a033",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vitality Generator": FF132ItemData(
        code=566,
        str_id="material_a034",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Bolt": FF132ItemData(
        code=567,
        str_id="material_a035",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Chip": FF132ItemData(
        code=568,
        str_id="material_a036",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Engine": FF132ItemData(
        code=569,
        str_id="material_a037",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Booster": FF132ItemData(
        code=570,
        str_id="material_a038",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Potent Generator": FF132ItemData(
        code=571,
        str_id="material_a039",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gogmagog Nail": FF132ItemData(
        code=572,
        str_id="material_b000",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gogmagogite": FF132ItemData(
        code=573,
        str_id="material_b001",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Chronomist": FF132ItemData(
        code=574,
        str_id="material_b002",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Giant Knuckle": FF132ItemData(
        code=575,
        str_id="material_b003",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Crystal Turbine": FF132ItemData(
        code=576,
        str_id="material_b004",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mutant Extract": FF132ItemData(
        code=577,
        str_id="material_b005",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ripened Flanjuice": FF132ItemData(
        code=578,
        str_id="material_b006",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Faeryl Fang": FF132ItemData(
        code=579,
        str_id="material_b007",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Insulated Cabling": FF132ItemData(
        code=580,
        str_id="material_j000",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Fiber-optic Cable": FF132ItemData(
        code=581,
        str_id="material_j001",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Liquid Crystal Lens": FF132ItemData(
        code=582,
        str_id="material_j002",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ring Joint": FF132ItemData(
        code=583,
        str_id="material_j003",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Epicyclic Gear": FF132ItemData(
        code=584,
        str_id="material_j004",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Crankshaft": FF132ItemData(
        code=585,
        str_id="material_j005",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Electrolytic Capacitor": FF132ItemData(
        code=586,
        str_id="material_j006",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Flywheel": FF132ItemData(
        code=587,
        str_id="material_j007",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Sprocket": FF132ItemData(
        code=588,
        str_id="material_j008",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Actuator": FF132ItemData(
        code=589,
        str_id="material_j009",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Spark Plug": FF132ItemData(
        code=590,
        str_id="material_j010",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Iridium Plug": FF132ItemData(
        code=591,
        str_id="material_j011",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Needle Valve": FF132ItemData(
        code=592,
        str_id="material_j012",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Butterfly Valve": FF132ItemData(
        code=593,
        str_id="material_j013",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Analog Circuit": FF132ItemData(
        code=594,
        str_id="material_j014",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Digital Circuit": FF132ItemData(
        code=595,
        str_id="material_j015",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gyroscope": FF132ItemData(
        code=596,
        str_id="material_j016",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Electrode": FF132ItemData(
        code=597,
        str_id="material_j017",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ceramic Armor": FF132ItemData(
        code=598,
        str_id="material_j018",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Chobham Armor": FF132ItemData(
        code=599,
        str_id="material_j019",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Radial Bearing": FF132ItemData(
        code=600,
        str_id="material_j020",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Thrust Bearing": FF132ItemData(
        code=601,
        str_id="material_j021",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Solenoid": FF132ItemData(
        code=602,
        str_id="material_j022",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mobius Coil": FF132ItemData(
        code=603,
        str_id="material_j023",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Tungsten Tube": FF132ItemData(
        code=604,
        str_id="material_j024",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Titanium Tube": FF132ItemData(
        code=605,
        str_id="material_j025",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Passive Detector": FF132ItemData(
        code=606,
        str_id="material_j026",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Active Detector": FF132ItemData(
        code=607,
        str_id="material_j027",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Transformer": FF132ItemData(
        code=608,
        str_id="material_j028",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Amplifier": FF132ItemData(
        code=609,
        str_id="material_j029",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Carburetor": FF132ItemData(
        code=610,
        str_id="material_j030",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Supercharger": FF132ItemData(
        code=611,
        str_id="material_j031",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Piezoelectric Element": FF132ItemData(
        code=612,
        str_id="material_j032",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Crystal Oscillator": FF132ItemData(
        code=613,
        str_id="material_j033",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Paraffin Oil": FF132ItemData(
        code=614,
        str_id="material_j034",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Silicone Oil": FF132ItemData(
        code=615,
        str_id="material_j035",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Synthetic Muscle": FF132ItemData(
        code=616,
        str_id="material_j036",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Turboprop": FF132ItemData(
        code=617,
        str_id="material_j037",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Turbojet": FF132ItemData(
        code=618,
        str_id="material_j038",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Tesla Turbine": FF132ItemData(
        code=619,
        str_id="material_j039",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Polymer Emulsion": FF132ItemData(
        code=620,
        str_id="material_j040",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ferroelectric Film": FF132ItemData(
        code=621,
        str_id="material_j041",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Superconductor": FF132ItemData(
        code=622,
        str_id="material_j042",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Perfect Conductor": FF132ItemData(
        code=623,
        str_id="material_j043",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Particle Accelerator": FF132ItemData(
        code=624,
        str_id="material_j044",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ultracompact Reactor": FF132ItemData(
        code=625,
        str_id="material_j045",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Begrimed Claw": FF132ItemData(
        code=626,
        str_id="material_m000",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Bestial Claw": FF132ItemData(
        code=627,
        str_id="material_m001",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gargantuan Claw": FF132ItemData(
        code=628,
        str_id="material_m002",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Hellish Talon": FF132ItemData(
        code=629,
        str_id="material_m003",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Shattered Bone": FF132ItemData(
        code=630,
        str_id="material_m004",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Sturdy Bone": FF132ItemData(
        code=631,
        str_id="material_m005",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Otherworldly Bone": FF132ItemData(
        code=632,
        str_id="material_m006",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ancient Bone": FF132ItemData(
        code=633,
        str_id="material_m007",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Moistened Scale": FF132ItemData(
        code=634,
        str_id="material_m009",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Seapetal Scale": FF132ItemData(
        code=635,
        str_id="material_m010",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Abyssal Scale": FF132ItemData(
        code=636,
        str_id="material_m011",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Sea King's Beard": FF132ItemData(
        code=637,
        str_id="material_m012",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Segmented Carapace": FF132ItemData(
        code=638,
        str_id="material_m013",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Iron Shell": FF132ItemData(
        code=639,
        str_id="material_m014",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Armored Shell": FF132ItemData(
        code=640,
        str_id="material_m015",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Regenerating Carapace": FF132ItemData(
        code=641,
        str_id="material_m016",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Chipped Fang": FF132ItemData(
        code=642,
        str_id="material_m017",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Wicked Fang": FF132ItemData(
        code=643,
        str_id="material_m018",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Monstrous Fang": FF132ItemData(
        code=644,
        str_id="material_m019",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Sinister Fang": FF132ItemData(
        code=645,
        str_id="material_m020",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Severed Wing": FF132ItemData(
        code=646,
        str_id="material_m021",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Scaled Wing": FF132ItemData(
        code=647,
        str_id="material_m022",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Abominable Wing": FF132ItemData(
        code=648,
        str_id="material_m023",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Menacing Wings": FF132ItemData(
        code=649,
        str_id="material_m024",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Molted Tail": FF132ItemData(
        code=650,
        str_id="material_m025",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Barbed Tail": FF132ItemData(
        code=651,
        str_id="material_m026",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Diabolic Tail": FF132ItemData(
        code=652,
        str_id="material_m027",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Entrancing Tail": FF132ItemData(
        code=653,
        str_id="material_m028",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Torn Leather": FF132ItemData(
        code=654,
        str_id="material_m029",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Thickened Hide": FF132ItemData(
        code=655,
        str_id="material_m030",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Smooth Hide": FF132ItemData(
        code=656,
        str_id="material_m031",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Supple Leather": FF132ItemData(
        code=657,
        str_id="material_m032",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gummy Oil": FF132ItemData(
        code=658,
        str_id="material_m033",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Fragrant Oil": FF132ItemData(
        code=659,
        str_id="material_m034",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Medicinal Oil": FF132ItemData(
        code=660,
        str_id="material_m035",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Esoteric Oil": FF132ItemData(
        code=661,
        str_id="material_m036",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Bomb Ashes": FF132ItemData(
        code=662,
        str_id="material_m041",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Bomb Fragment": FF132ItemData(
        code=663,
        str_id="material_m042",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Bomb Shell": FF132ItemData(
        code=664,
        str_id="material_m043",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Bomb Core": FF132ItemData(
        code=665,
        str_id="material_m044",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Murky Ooze": FF132ItemData(
        code=666,
        str_id="material_m045",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Vibrant Ooze": FF132ItemData(
        code=667,
        str_id="material_m046",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Transparent Ooze": FF132ItemData(
        code=668,
        str_id="material_m047",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Wonder Gel": FF132ItemData(
        code=669,
        str_id="material_m048",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Fractured Horn": FF132ItemData(
        code=670,
        str_id="material_m049",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Spined Horn": FF132ItemData(
        code=671,
        str_id="material_m050",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Fiendish Horn": FF132ItemData(
        code=672,
        str_id="material_m051",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Infernal Horn": FF132ItemData(
        code=673,
        str_id="material_m052",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Strange Fluid": FF132ItemData(
        code=674,
        str_id="material_m053",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Enigmatic Fluid": FF132ItemData(
        code=675,
        str_id="material_m054",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mysterious Fluid": FF132ItemData(
        code=676,
        str_id="material_m055",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Ineffable Fluid": FF132ItemData(
        code=677,
        str_id="material_m056",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Cie'th Tear": FF132ItemData(
        code=678,
        str_id="material_m057",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Tear of Frustration": FF132ItemData(
        code=679,
        str_id="material_m058",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Tear of Remorse": FF132ItemData(
        code=680,
        str_id="material_m059",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Tear of Woe": FF132ItemData(
        code=681,
        str_id="material_m060",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Chocobo Plume": FF132ItemData(
        code=682,
        str_id="material_m061",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Chocobo Tail Feather": FF132ItemData(
        code=683,
        str_id="material_m062",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Green Needle": FF132ItemData(
        code=684,
        str_id="material_m063",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Dawnlight Dew": FF132ItemData(
        code=685,
        str_id="material_m064",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Dusklight Dew": FF132ItemData(
        code=686,
        str_id="material_m065",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gloomstalk": FF132ItemData(
        code=687,
        str_id="material_m066",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Sunpetal": FF132ItemData(
        code=688,
        str_id="material_m067",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Red Mycelium": FF132ItemData(
        code=689,
        str_id="material_m068",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Blue Mycelium": FF132ItemData(
        code=690,
        str_id="material_m069",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "White Mycelium": FF132ItemData(
        code=691,
        str_id="material_m070",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Black Mycelium": FF132ItemData(
        code=692,
        str_id="material_m071",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Succulent Fruit": FF132ItemData(
        code=693,
        str_id="material_m072",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Malodorous Fruit": FF132ItemData(
        code=694,
        str_id="material_m073",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Moonblossom Seed": FF132ItemData(
        code=695,
        str_id="material_m074",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Starblossom Seed": FF132ItemData(
        code=696,
        str_id="material_m075",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Perfume": FF132ItemData(
        code=697,
        str_id="material_m076",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Pot Shard": FF132ItemData(
        code=698,
        str_id="material_m077",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Fractal Pot": FF132ItemData(
        code=699,
        str_id="material_m078",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Millerite": FF132ItemData(
        code=700,
        str_id="material_o000",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Rhodochrosite": FF132ItemData(
        code=701,
        str_id="material_o001",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Cobaltite": FF132ItemData(
        code=702,
        str_id="material_o002",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Perovskite": FF132ItemData(
        code=703,
        str_id="material_o003",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Uraninite": FF132ItemData(
        code=704,
        str_id="material_o004",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Mnar Stone": FF132ItemData(
        code=705,
        str_id="material_o005",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Scarletite": FF132ItemData(
        code=706,
        str_id="material_o006",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Adamantite": FF132ItemData(
        code=707,
        str_id="material_o007",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Dark Matter": FF132ItemData(
        code=708,
        str_id="material_o008",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Trapezohedron": FF132ItemData(
        code=709,
        str_id="material_o009",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gold Dust": FF132ItemData(
        code=710,
        str_id="material_o010",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Gold Nugget": FF132ItemData(
        code=711,
        str_id="material_o011",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Platinum Ingot": FF132ItemData(
        code=712,
        str_id="material_o012",
        classification=ItemClassification.filler,
        category="Material",
        weight=22400
    ),
    "Silver Lobo": FF132ItemData(
        code=713,
        str_id="mcr_k002",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gorgonopsid": FF132ItemData(
        code=714,
        str_id="mcr_k003",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Mánagarmr": FF132ItemData(
        code=715,
        str_id="mcr_k005",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Flanbanero": FF132ItemData(
        code=716,
        str_id="mcr_k008",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Flanborg": FF132ItemData(
        code=717,
        str_id="mcr_k010",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Dreadnought": FF132ItemData(
        code=718,
        str_id="mcr_k012",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Feral Behemoth": FF132ItemData(
        code=719,
        str_id="mcr_k015",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Orion": FF132ItemData(
        code=720,
        str_id="mcr_k018",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Yaksha": FF132ItemData(
        code=721,
        str_id="mcr_k036",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Triffid": FF132ItemData(
        code=722,
        str_id="mcr_k037",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Vespid": FF132ItemData(
        code=723,
        str_id="mcr_k038",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Barbed Specter": FF132ItemData(
        code=724,
        str_id="mcr_k039",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Vespid Soldier": FF132ItemData(
        code=725,
        str_id="mcr_k040",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gremlin": FF132ItemData(
        code=726,
        str_id="mcr_k041",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Imp": FF132ItemData(
        code=727,
        str_id="mcr_k042",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Zwerg Scandroid": FF132ItemData(
        code=728,
        str_id="mcr_k043",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Leyak": FF132ItemData(
        code=729,
        str_id="mcr_k045",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Garuda": FF132ItemData(
        code=730,
        str_id="mcr_k048",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Munchkin": FF132ItemData(
        code=731,
        str_id="mcr_k054",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Goblin Chieftain": FF132ItemData(
        code=732,
        str_id="mcr_k056",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Munchkin Maestro": FF132ItemData(
        code=733,
        str_id="mcr_k057",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pulsework Soldier": FF132ItemData(
        code=734,
        str_id="mcr_k063",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pulsework Knight": FF132ItemData(
        code=735,
        str_id="mcr_k064",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pulsework Gladiator": FF132ItemData(
        code=736,
        str_id="mcr_k065",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Bomb": FF132ItemData(
        code=737,
        str_id="mcr_k066",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Navidon": FF132ItemData(
        code=738,
        str_id="mcr_k069",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Lucidon": FF132ItemData(
        code=739,
        str_id="mcr_k071",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Thermadon": FF132ItemData(
        code=740,
        str_id="mcr_k072",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Greater Behemoth": FF132ItemData(
        code=741,
        str_id="mcr_k075",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Proto-behemoth": FF132ItemData(
        code=742,
        str_id="mcr_k077",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Flanitor": FF132ItemData(
        code=743,
        str_id="mcr_k079",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Goblin?": FF132ItemData(
        code=744,
        str_id="mcr_k094",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Crawler": FF132ItemData(
        code=745,
        str_id="mcr_k099",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Frag Leech": FF132ItemData(
        code=746,
        str_id="mcr_k102",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Bloodfang Bass": FF132ItemData(
        code=747,
        str_id="mcr_k123",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Breshan Bass": FF132ItemData(
        code=748,
        str_id="mcr_k124",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Hedge Frog": FF132ItemData(
        code=749,
        str_id="mcr_k125",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Mud Frog": FF132ItemData(
        code=750,
        str_id="mcr_k126",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Ceratosaur": FF132ItemData(
        code=751,
        str_id="mcr_k127",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Ceratoraptor": FF132ItemData(
        code=752,
        str_id="mcr_k128",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Thexteron": FF132ItemData(
        code=753,
        str_id="mcr_k150",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Viking": FF132ItemData(
        code=754,
        str_id="mcr_k152",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Phosphoric Ooze": FF132ItemData(
        code=755,
        str_id="mcr_k172",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Garchimacera": FF132ItemData(
        code=756,
        str_id="mcr_k173",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Rangda": FF132ItemData(
        code=757,
        str_id="mcr_k174",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Hoplite": FF132ItemData(
        code=758,
        str_id="mcr_k182",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Yakshini": FF132ItemData(
        code=759,
        str_id="mcr_k185",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Microchu": FF132ItemData(
        code=760,
        str_id="mcr_k190",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Ahriman": FF132ItemData(
        code=761,
        str_id="mcr_k206",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Zwerg Metrodroid": FF132ItemData(
        code=762,
        str_id="mcr_k211",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Svarog": FF132ItemData(
        code=763,
        str_id="mcr_k213",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Circuitron": FF132ItemData(
        code=764,
        str_id="mcr_k214",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cryohedron": FF132ItemData(
        code=765,
        str_id="mcr_k215",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cactuar": FF132ItemData(
        code=766,
        str_id="mcr_k253",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Tonberry": FF132ItemData(
        code=767,
        str_id="mcr_k254",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Metal Gigantuar": FF132ItemData(
        code=768,
        str_id="mcr_k255",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Flowering Cactuar": FF132ItemData(
        code=769,
        str_id="mcr_k256",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gigantuar": FF132ItemData(
        code=770,
        str_id="mcr_k257",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Nekton": FF132ItemData(
        code=771,
        str_id="mcr_k270",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Meonekton": FF132ItemData(
        code=772,
        str_id="mcr_k271",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cait Sith": FF132ItemData(
        code=773,
        str_id="mcr_k273",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Miniflan": FF132ItemData(
        code=774,
        str_id="mcr_k275",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Uridimmu": FF132ItemData(
        code=775,
        str_id="mcr_k400",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Nanochu": FF132ItemData(
        code=776,
        str_id="mcr_k423",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Luminous Puma": FF132ItemData(
        code=777,
        str_id="mcr_k430",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Seeping Brie": FF132ItemData(
        code=778,
        str_id="mcr_k432",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Albino Lobo": FF132ItemData(
        code=779,
        str_id="mcr_k433",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Flandit": FF132ItemData(
        code=780,
        str_id="mcr_k434",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Garganzola": FF132ItemData(
        code=781,
        str_id="mcr_k435",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Flangonzola": FF132ItemData(
        code=782,
        str_id="mcr_k436",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Fencer": FF132ItemData(
        code=783,
        str_id="mcr_k437",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Yeoman": FF132ItemData(
        code=784,
        str_id="mcr_k438",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gandayaks": FF132ItemData(
        code=785,
        str_id="mcr_k441",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gahongas": FF132ItemData(
        code=786,
        str_id="mcr_k442",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Clematis": FF132ItemData(
        code=787,
        str_id="mcr_k443",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Necrosis": FF132ItemData(
        code=788,
        str_id="mcr_k444",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Koboldroid Yin": FF132ItemData(
        code=789,
        str_id="mcr_k445",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Koboldroid Yang": FF132ItemData(
        code=790,
        str_id="mcr_k446",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Buccaboo": FF132ItemData(
        code=791,
        str_id="mcr_k447",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gancanagh": FF132ItemData(
        code=792,
        str_id="mcr_k448",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Buccaboo Ace": FF132ItemData(
        code=793,
        str_id="mcr_k449",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Gancanagh Ace": FF132ItemData(
        code=794,
        str_id="mcr_k450",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Sahagin Prince": FF132ItemData(
        code=795,
        str_id="mcr_k451",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cloudburst": FF132ItemData(
        code=796,
        str_id="mcr_k452",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Tempest": FF132ItemData(
        code=797,
        str_id="mcr_k453",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Debris": FF132ItemData(
        code=798,
        str_id="mcr_k454",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Reaver": FF132ItemData(
        code=799,
        str_id="mcr_k455",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Zaghnal": FF132ItemData(
        code=800,
        str_id="mcr_k456",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Narasimha": FF132ItemData(
        code=801,
        str_id="mcr_k457",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Vodianoi": FF132ItemData(
        code=802,
        str_id="mcr_k458",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Samovira": FF132ItemData(
        code=803,
        str_id="mcr_k459",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Shaguma": FF132ItemData(
        code=804,
        str_id="mcr_k460",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Haguma": FF132ItemData(
        code=805,
        str_id="mcr_k461",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Dendrobium": FF132ItemData(
        code=806,
        str_id="mcr_k462",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Mandrake": FF132ItemData(
        code=807,
        str_id="mcr_k463",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Mewmao": FF132ItemData(
        code=808,
        str_id="mcr_k490",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Schrodinger": FF132ItemData(
        code=809,
        str_id="mcr_k491",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Forked Cat": FF132ItemData(
        code=810,
        str_id="mcr_k492",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Clione": FF132ItemData(
        code=811,
        str_id="mcr_k493",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pleuston": FF132ItemData(
        code=812,
        str_id="mcr_k494",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Chelicerata": FF132ItemData(
        code=813,
        str_id="mcr_k495",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pantopoda": FF132ItemData(
        code=814,
        str_id="mcr_k496",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Bamapama": FF132ItemData(
        code=815,
        str_id="mcr_k640",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Mimi": FF132ItemData(
        code=816,
        str_id="mcr_k641",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Fachan": FF132ItemData(
        code=817,
        str_id="mcr_k642",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Unsaganashi": FF132ItemData(
        code=818,
        str_id="mcr_k643",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Amanojaku": FF132ItemData(
        code=819,
        str_id="mcr_k644",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Notsugo": FF132ItemData(
        code=820,
        str_id="mcr_k645",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Vouivre": FF132ItemData(
        code=821,
        str_id="mcr_k646",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Kanna Kamuy": FF132ItemData(
        code=822,
        str_id="mcr_k647",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Deathgaze": FF132ItemData(
        code=823,
        str_id="mcr_k649",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Moblin": FF132ItemData(
        code=824,
        str_id="mcr_k650",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Major Moblin": FF132ItemData(
        code=825,
        str_id="mcr_k651",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Swampmonk": FF132ItemData(
        code=826,
        str_id="mcr_k652",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Apkallu": FF132ItemData(
        code=827,
        str_id="mcr_k653",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Oannes": FF132ItemData(
        code=828,
        str_id="mcr_k654",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Glyptodon": FF132ItemData(
        code=829,
        str_id="mcr_k655",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Bunkerbeast": FF132ItemData(
        code=830,
        str_id="mcr_k656",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Calautidon": FF132ItemData(
        code=831,
        str_id="mcr_k657",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Sarracenia": FF132ItemData(
        code=832,
        str_id="mcr_k660",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Spiranthes": FF132ItemData(
        code=833,
        str_id="mcr_k661",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Caterchipillar": FF132ItemData(
        code=834,
        str_id="mcr_k662",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Exoray": FF132ItemData(
        code=835,
        str_id="mcr_k663",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Dragoon": FF132ItemData(
        code=836,
        str_id="mcr_k664",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Spiceacilian": FF132ItemData(
        code=837,
        str_id="mcr_k665",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Tabasco Toad": FF132ItemData(
        code=838,
        str_id="mcr_k666",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pitterpatter": FF132ItemData(
        code=839,
        str_id="mcr_k667",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Chunerpeton": FF132ItemData(
        code=840,
        str_id="mcr_k668",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Testudo": FF132ItemData(
        code=841,
        str_id="mcr_k672",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Scutari": FF132ItemData(
        code=842,
        str_id="mcr_k673",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Chichu": FF132ItemData(
        code=843,
        str_id="mcr_k677",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Xolotl": FF132ItemData(
        code=844,
        str_id="mcr_k678",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Miquiztli": FF132ItemData(
        code=845,
        str_id="mcr_k679",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Tezcatlipoca": FF132ItemData(
        code=846,
        str_id="mcr_k681",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Metallicactuar": FF132ItemData(
        code=847,
        str_id="mcr_k682",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cactuaroni": FF132ItemData(
        code=848,
        str_id="mcr_k683",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cactuarama": FF132ItemData(
        code=849,
        str_id="mcr_k684",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Cactuarina": FF132ItemData(
        code=850,
        str_id="mcr_k685",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Don Tonberry": FF132ItemData(
        code=851,
        str_id="mcr_k686",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Apotamkin": FF132ItemData(
        code=852,
        str_id="mcr_k851",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Illuyankas": FF132ItemData(
        code=853,
        str_id="mcr_k852",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Grenade": FF132ItemData(
        code=854,
        str_id="mcr_k853",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Lancer": FF132ItemData(
        code=855,
        str_id="mcr_k856",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Pink Lily": FF132ItemData(
        code=856,
        str_id="mcr_k861",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Golden Chocobo": FF132ItemData(
        code=857,
        str_id="mcr_k865",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Silver Chocobo": FF132ItemData(
        code=858,
        str_id="mcr_k866",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "White Chocobo": FF132ItemData(
        code=859,
        str_id="mcr_k867",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Black Chocobo": FF132ItemData(
        code=860,
        str_id="mcr_k868",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Blue Chocobo": FF132ItemData(
        code=861,
        str_id="mcr_k869",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Red Chocobo": FF132ItemData(
        code=862,
        str_id="mcr_k870",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Green Chocobo": FF132ItemData(
        code=863,
        str_id="mcr_k871",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Purple Chocobo": FF132ItemData(
        code=864,
        str_id="mcr_k872",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Chocobo": FF132ItemData(
        code=865,
        str_id="mcr_k882",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Twilight Odin": FF132ItemData(
        code=866,
        str_id="mcr_k895",
        classification=ItemClassification.useful,
        category="Monster Crystal"
    ),
    "Typhon": FF132ItemData(
        code=867,
        str_id="mcr_k950",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Ultros": FF132ItemData(
        code=868,
        str_id="mcr_k951",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Omega": FF132ItemData(
        code=869,
        str_id="mcr_k952",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Gilgamesh": FF132ItemData(
        code=870,
        str_id="mcr_k953",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "PuPu": FF132ItemData(
        code=871,
        str_id="mcr_k954",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Valfodr": FF132ItemData(
        code=872,
        str_id="mcr_k959",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Nabaat": FF132ItemData(
        code=873,
        str_id="mcr_k961",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Lieutenant Amodar": FF132ItemData(
        code=874,
        str_id="mcr_k962",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Lightning A": FF132ItemData(
        code=875,
        str_id="mcr_k969",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Lightning B": FF132ItemData(
        code=876,
        str_id="mcr_k971",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Snow": FF132ItemData(
        code=877,
        str_id="mcr_k973",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Sazh": FF132ItemData(
        code=878,
        str_id="mcr_k974",
        classification=ItemClassification.useful,
        category="Monster Crystal",
        traits=["DLC"]
    ),
    "Vagabond Artefact": FF132ItemData(
        code=879,
        str_id="opt_aaea02_sp",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Tower Artefact": FF132ItemData(
        code=880,
        str_id="opt_acea01_gt",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Eclipse Artefact": FF132ItemData(
        code=881,
        str_id="opt_bjaa01_gy",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Reunion Artefact": FF132ItemData(
        code=882,
        str_id="opt_bjaa02_sn",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Artefact of Rebirth": FF132ItemData(
        code=883,
        str_id="opt_gtca01_aa",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Artefact of Origins": FF132ItemData(
        code=884,
        str_id="opt_gwca01_gh",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Hollow Artefact": FF132ItemData(
        code=885,
        str_id="opt_gyaa01_gw",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Giant's Artefact": FF132ItemData(
        code=886,
        str_id="opt_hmaa01_bj",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Artefact of the Ark": FF132ItemData(
        code=887,
        str_id="opt_hmha01_ac",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Wild Artefact": FF132ItemData(
        code=888,
        str_id="opt_silver",
        classification=ItemClassification.filler,
        category="Artefact",
        weight=140,
        traits=["Wild"]
    ),
    "Combat Artefact": FF132ItemData(
        code=889,
        str_id="opt_snda01_cl",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Thundering Artefact": FF132ItemData(
        code=890,
        str_id="opt_snda02_gd",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Frozen Artefact": FF132ItemData(
        code=891,
        str_id="opt_bjaa03_bj",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Overgrown Artefact": FF132ItemData(
        code=892,
        str_id="opt_ddha01_bj",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Artefact of Penumbra": FF132ItemData(
        code=893,
        str_id="opt_bjba01_gy",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Spire Artefact": FF132ItemData(
        code=894,
        str_id="opt_ghaa01_gt",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Blitz Artefact": FF132ItemData(
        code=895,
        str_id="opt_gdaa01_vp",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Artefact of Umbra": FF132ItemData(
        code=896,
        str_id="opt_acea02_gy",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Rainbow Artefact": FF132ItemData(
        code=897,
        str_id="opt_gyba01_sn",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Sandstorm Artefact": FF132ItemData(
        code=898,
        str_id="opt_gtca02_gw",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Arenaceous Artefact": FF132ItemData(
        code=899,
        str_id="opt_gwda01_gw",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "Artefact of Wrack and Ruin": FF132ItemData(
        code=900,
        str_id="opt_aaea03_vp",
        classification=ItemClassification.progression,
        category="Artefact",
        traits=["Artefact"]
    ),
    "'Promises' Gate Seal": FF132ItemData(
        code=901,
        str_id="opt_aaea_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Flight' Gate Seal": FF132ItemData(
        code=902,
        str_id="opt_acea_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Final Battle' Gate Seal": FF132ItemData(
        code=903,
        str_id="opt_acfa_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Scars' Gate Seal": FF132ItemData(
        code=904,
        str_id="opt_bjaa_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Disaster' Gate Seal": FF132ItemData(
        code=905,
        str_id="opt_bjba_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Labyrinth' Gate Seal": FF132ItemData(
        code=906,
        str_id="opt_bjda_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Prediction' Gate Seal": FF132ItemData(
        code=907,
        str_id="opt_clza_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Eternity' Gate Seal": FF132ItemData(
        code=908,
        str_id="opt_csza_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Determination' Gate Seal": FF132ItemData(
        code=909,
        str_id="opt_ddha_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'The Calm' Gate Seal": FF132ItemData(
        code=910,
        str_id="opt_gdza_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'The Fall' Gate Seal": FF132ItemData(
        code=911,
        str_id="opt_ghaa_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Facts' Gate Seal": FF132ItemData(
        code=912,
        str_id="opt_gtca_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Silence' Gate Seal": FF132ItemData(
        code=913,
        str_id="opt_gtda_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Encounters' Gate Seal": FF132ItemData(
        code=914,
        str_id="opt_gwca_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'How Things Were' Gate Seal": FF132ItemData(
        code=915,
        str_id="opt_gwda_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Hometown' Gate Seal": FF132ItemData(
        code=916,
        str_id="opt_gwea_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Visions' Gate Seal": FF132ItemData(
        code=917,
        str_id="opt_gyaa_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Reminiscence' Gate Seal": FF132ItemData(
        code=918,
        str_id="opt_gyba_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Maleficence' Gate Seal": FF132ItemData(
        code=919,
        str_id="opt_gyca_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Leaving' Gate Seal": FF132ItemData(
        code=920,
        str_id="opt_hmaa_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Farewells' Gate Seal": FF132ItemData(
        code=921,
        str_id="opt_snda_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Thunderstruck' Gate Seal": FF132ItemData(
        code=922,
        str_id="opt_snea_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Sisters' Gate Seal": FF132ItemData(
        code=923,
        str_id="opt_spza_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Hope' Gate Seal": FF132ItemData(
        code=924,
        str_id="opt_vaza_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Afterimage' Gate Seal": FF132ItemData(
        code=925,
        str_id="opt_vpba_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "'Return' Gate Seal": FF132ItemData(
        code=926,
        str_id="opt_vpca_re",
        classification=ItemClassification.useful,
        category="Gate Seal",
        traits=["GateSeal"]
    ),
    "Map of Academia": FF132ItemData(
        code=927,
        str_id="tmap_ac",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of Academia 500 AF": FF132ItemData(
        code=928,
        str_id="tmap_af",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Bresha Ruins": FF132ItemData(
        code=929,
        str_id="tmap_bj",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Coliseum": FF132ItemData(
        code=930,
        str_id="tmap_cl",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of Serendipity": FF132ItemData(
        code=931,
        str_id="tmap_cs",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of a Dying World": FF132ItemData(
        code=932,
        str_id="tmap_dd",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Steppe": FF132ItemData(
        code=933,
        str_id="tmap_gd",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of Augusta Tower": FF132ItemData(
        code=934,
        str_id="tmap_gt",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of Oerba": FF132ItemData(
        code=935,
        str_id="tmap_gw",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Yaschas Massif": FF132ItemData(
        code=936,
        str_id="tmap_gy",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of New Bodhum 700 AF": FF132ItemData(
        code=937,
        str_id="tmap_hh",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of New Bodhum": FF132ItemData(
        code=938,
        str_id="tmap_hm",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Sunleth Waterscape": FF132ItemData(
        code=939,
        str_id="tmap_sn",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Void Beyond": FF132ItemData(
        code=940,
        str_id="tmap_sp",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Map of the Vile Peaks": FF132ItemData(
        code=941,
        str_id="tmap_vp",
        classification=ItemClassification.filler,
        category="Map",
        weight=50
    ),
    "Flame Fossil": FF132ItemData(
        code=942,
        str_id="wea_noe_001",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Howling Soul": FF132ItemData(
        code=943,
        str_id="wea_noe_002",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Volatile Spark": FF132ItemData(
        code=944,
        str_id="wea_noe_003",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Blazing Spirit": FF132ItemData(
        code=945,
        str_id="wea_noe_004",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Vajradanda": FF132ItemData(
        code=946,
        str_id="wea_noe_005",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Survivor's Edge": FF132ItemData(
        code=947,
        str_id="wea_noe_006",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Avenger's Edge": FF132ItemData(
        code=948,
        str_id="wea_noe_007",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Shellbreaker": FF132ItemData(
        code=949,
        str_id="wea_noe_008",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Fragarach": FF132ItemData(
        code=950,
        str_id="wea_noe_009",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Grasitha": FF132ItemData(
        code=951,
        str_id="wea_noe_010",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Rune Tooth": FF132ItemData(
        code=952,
        str_id="wea_noe_011",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Sargatanas": FF132ItemData(
        code=953,
        str_id="wea_noe_012",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Nomad's Machete": FF132ItemData(
        code=954,
        str_id="wea_noe_013",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Orochi": FF132ItemData(
        code=955,
        str_id="wea_noe_014",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Romulus & Remus": FF132ItemData(
        code=956,
        str_id="wea_noe_015",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Guardian's Edge": FF132ItemData(
        code=957,
        str_id="wea_noe_016",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Blessed Blade": FF132ItemData(
        code=958,
        str_id="wea_noe_017",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Sacred Cross": FF132ItemData(
        code=959,
        str_id="wea_noe_018",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "The Tower": FF132ItemData(
        code=960,
        str_id="wea_noe_019",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Mac an Luin": FF132ItemData(
        code=961,
        str_id="wea_noe_020",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "In Paradisum": FF132ItemData(
        code=962,
        str_id="wea_noe_021",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Odinblade": FF132ItemData(
        code=963,
        str_id="wea_noe_022",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Catastrophe Blade": FF132ItemData(
        code=964,
        str_id="wea_noe_023",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Muramasa": FF132ItemData(
        code=965,
        str_id="wea_noe_024",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Catastrophe Blade: ∑": FF132ItemData(
        code=966,
        str_id="wea_noe_025",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Catastrophe Blade: Ω": FF132ItemData(
        code=967,
        str_id="wea_noe_026",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Catastrophe Blade: ∞": FF132ItemData(
        code=968,
        str_id="wea_noe_027",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Muramasa: Kiku": FF132ItemData(
        code=969,
        str_id="wea_noe_028",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Muramasa: Sakura": FF132ItemData(
        code=970,
        str_id="wea_noe_029",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "True Muramasa": FF132ItemData(
        code=971,
        str_id="wea_noe_030",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Starseeker": FF132ItemData(
        code=972,
        str_id="wea_ser_001",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Meteorblaze": FF132ItemData(
        code=973,
        str_id="wea_ser_002",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Lunar Stinger": FF132ItemData(
        code=974,
        str_id="wea_ser_003",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Raging Arc": FF132ItemData(
        code=975,
        str_id="wea_ser_004",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Izanami": FF132ItemData(
        code=976,
        str_id="wea_ser_005",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Amazon Bow": FF132ItemData(
        code=977,
        str_id="wea_ser_006",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Fellowship Arc": FF132ItemData(
        code=978,
        str_id="wea_ser_007",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Trollspike": FF132ItemData(
        code=979,
        str_id="wea_ser_008",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Fatal Barb": FF132ItemData(
        code=980,
        str_id="wea_ser_009",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Gandiva": FF132ItemData(
        code=981,
        str_id="wea_ser_010",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Faerie's Bow": FF132ItemData(
        code=982,
        str_id="wea_ser_011",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Rune Feather": FF132ItemData(
        code=983,
        str_id="wea_ser_012",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Angel's Bow": FF132ItemData(
        code=984,
        str_id="wea_ser_013",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Eurytos's Bow": FF132ItemData(
        code=985,
        str_id="wea_ser_014",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Indrajit": FF132ItemData(
        code=986,
        str_id="wea_ser_015",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Butterfly Bow": FF132ItemData(
        code=987,
        str_id="wea_ser_016",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Wild Chorus": FF132ItemData(
        code=988,
        str_id="wea_ser_017",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Chrysalis Arc": FF132ItemData(
        code=989,
        str_id="wea_ser_018",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Nagaraja": FF132ItemData(
        code=990,
        str_id="wea_ser_019",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Sagittarius": FF132ItemData(
        code=991,
        str_id="wea_ser_020",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Arcus Chronica": FF132ItemData(
        code=992,
        str_id="wea_ser_021",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Odinbolt": FF132ItemData(
        code=993,
        str_id="wea_ser_022",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50
    ),
    "Seraphic Wing": FF132ItemData(
        code=994,
        str_id="wea_ser_023",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Azrael": FF132ItemData(
        code=995,
        str_id="wea_ser_024",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Genji Bow": FF132ItemData(
        code=996,
        str_id="wea_ser_025",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Seraphic Wing: ∑": FF132ItemData(
        code=997,
        str_id="wea_ser_026",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Seraphic Wing: Ω": FF132ItemData(
        code=998,
        str_id="wea_ser_027",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Seraphic Wing: ∞": FF132ItemData(
        code=999,
        str_id="wea_ser_028",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Azrael: ∑": FF132ItemData(
        code=1000,
        str_id="wea_ser_029",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Azrael: Ω": FF132ItemData(
        code=1001,
        str_id="wea_ser_030",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Azrael: ∞": FF132ItemData(
        code=1002,
        str_id="wea_ser_031",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Genji Bow: Kiku": FF132ItemData(
        code=1003,
        str_id="wea_ser_032",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Genji Bow: Sakura": FF132ItemData(
        code=1004,
        str_id="wea_ser_033",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "True Genji Bow": FF132ItemData(
        code=1005,
        str_id="wea_ser_034",
        classification=ItemClassification.filler,
        category="Weapon",
        weight=50,
        traits=["DLC"]
    ),
    "Mog's Manifestation": FF132ItemData(
        code=1006,
        str_id="privilege01",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Bargain Hunter": FF132ItemData(
        code=1007,
        str_id="privilege02",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Haggler": FF132ItemData(
        code=1008,
        str_id="privilege03",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Chocobo Music (Cocoon)": FF132ItemData(
        code=1009,
        str_id="privilege04",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Anti-grav Jump": FF132ItemData(
        code=1010,
        str_id="privilege05",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Paradox Scope (Skill)": FF132ItemData(
        code=1011,
        str_id="privilege06",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Rolling in CP": FF132ItemData(
        code=1012,
        str_id="privilege08",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Mobile Mog": FF132ItemData(
        code=1013,
        str_id="privilege10",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Monster Collector": FF132ItemData(
        code=1014,
        str_id="privilege11",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Encounter Master (More)": FF132ItemData(
        code=1015,
        str_id="privilege12",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Encounter Master (Less)": FF132ItemData(
        code=1016,
        str_id="privilege13",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Battlemania": FF132ItemData(
        code=1017,
        str_id="privilege14",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Field Killer": FF132ItemData(
        code=1018,
        str_id="privilege15",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Eyes of the Goddess": FF132ItemData(
        code=1019,
        str_id="privilege18",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Chocobo Music (Pulse)": FF132ItemData(
        code=1020,
        str_id="privilege20",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Chocobo Music (Crazy)": FF132ItemData(
        code=1021,
        str_id="privilege21",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "Chocobo Music (Race)": FF132ItemData(
        code=1022,
        str_id="privilege22",
        classification=ItemClassification.progression,
        category="FragmentSkill",
        traits=["FragmentSkill"]
    ),
    "10 Gil": FF132ItemData(
        code=1023,
        str_id="",
        classification=ItemClassification.filler,
        category="Gil",
        weight=500,
        amount=10,
        duplicate_amount=0
    ),
    "500 Gil": FF132ItemData(
        code=1024,
        str_id="",
        classification=ItemClassification.filler,
        category="Gil",
        weight=7000,
        amount=500,
        duplicate_amount=0
    ),
    "1000 Gil": FF132ItemData(
        code=1025,
        str_id="",
        classification=ItemClassification.filler,
        category="Gil",
        weight=9000,
        amount=1000,
        duplicate_amount=0
    ),
    "2500 Gil": FF132ItemData(
        code=1026,
        str_id="",
        classification=ItemClassification.filler,
        category="Gil",
        weight=6000,
        amount=2500,
        duplicate_amount=0
    ),
    "7500 Gil": FF132ItemData(
        code=1027,
        str_id="",
        classification=ItemClassification.filler,
        category="Gil",
        weight=4000,
        amount=7500,
        duplicate_amount=0
    ),
    "20000 Gil": FF132ItemData(
        code=1028,
        str_id="",
        classification=ItemClassification.filler,
        category="Gil",
        weight=1000,
        amount=20000,
        duplicate_amount=0
    ),
}

item_table = {name: data.code for name, data in item_data_table.items()}
inv_item_table = {data.code: name for name, data in item_data_table.items()}

filler_items = [name for name, data in item_data_table.items()
                if data.classification == ItemClassification.filler and data.weight > 0]
filler_weights = [item_data_table[name].weight for name in filler_items]
