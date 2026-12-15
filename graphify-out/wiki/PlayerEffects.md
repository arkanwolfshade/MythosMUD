# PlayerEffects

> 12 nodes

## Key Concepts

- **PlayerEffects** (20 connections) — `server/game/effect_store.py`
- **UUID** (6 connections)
- **.add()** (5 connections) — `server/game/effect_store.py`
- **.add_content()** (5 connections) — `server/game/effect_store.py`
- **.clear_instance_scoped()** (3 connections) — `server/game/effect_store.py`
- **.remove_by_type()** (3 connections) — `server/game/effect_store.py`
- **.__init__()** (2 connections) — `server/game/effect_store.py`
- **Start and end a player's status effects, each call as one registry unit.** (1 connections) — `server/game/effect_store.py`
- **Start an effect lasting ``remaining_seconds`` online game seconds (None = until…** (1 connections) — `server/game/effect_store.py`
- **Start a content-written effect (see the module doc) for the player; returns the…** (1 connections) — `server/game/effect_store.py`
- **End every effect of one type on the player; returns how many.** (1 connections) — `server/game/effect_store.py`
- **End the effects tied to the player's (lost) instance; returns how many.** (1 connections) — `server/game/effect_store.py`

## Relationships

- [PlayerEffectsPart](PlayerEffectsPart.md) (7 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (3 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (1 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)

## Source Files

- `server/game/effect_store.py`

## Audit Trail

- EXTRACTED: 30 (88%)
- INFERRED: 4 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*