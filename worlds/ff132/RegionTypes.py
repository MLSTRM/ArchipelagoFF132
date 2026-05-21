from typing import Dict, List, NamedTuple, Optional
from BaseClasses import Region
from enum import IntEnum

class FF132RegionType(IntEnum):
    HistoriaCrux = 0
    CruxLocation = 1
    TreasureGroup = 2
    EmptyNode = 3
    ParadoxEndingLocation = 4
    DLCCruxLocation = 5

class FF132Region(Region):
    game: str = "Final Fantasy XIII-2"

class FF132RegionData(NamedTuple):
    connecting_regions: List[str]
    alias: str
    type: FF132RegionType
    map_id: Optional[int] = None
    secondary_index: Optional[int] = None