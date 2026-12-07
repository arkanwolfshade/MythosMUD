"""The type runtime code uses for a player it reads (or mirrors a registry change onto), ADR-029 step 9e.

Runtime code is annotated ``PlayerData`` instead of the ORM ``Player``, so it no longer names the mapped class: it
accepts a detached ``PlayerSnapshot`` (what the registry-backed reads return) and, while tests and persistence still
build them, an ORM row. Both have the same accessors, because they share one implementation
(``models/player_snapshot.py``). Once nothing outside persistence builds an ORM ``Player``, this is the snapshot alone.

It is a union rather than a Protocol because the type checker will not match SQLAlchemy's ``Mapped[str]`` columns
against a protocol's plain ``str`` attributes, which would reject every test that hands in an ORM row.
"""

from __future__ import annotations

from .player import Player
from .player_snapshot import PlayerSnapshot

type PlayerData = Player | PlayerSnapshot

# For ``isinstance``: the classes ``PlayerData`` stands for.
PLAYER_TYPES: tuple[type[Player], type[PlayerSnapshot]] = (Player, PlayerSnapshot)
