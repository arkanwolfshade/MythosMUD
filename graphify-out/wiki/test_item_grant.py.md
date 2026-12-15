# test_item_grant.py

> 27 nodes

## Key Concepts

- **test_item_grant.py** (26 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **_granter()** (15 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **item_grant.py** (11 connections) — `server/game/items/item_grant.py`
- **ItemGranter** (9 connections) — `server/game/items/item_grant.py`
- **_Prototypes** (4 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **_committed()** (4 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **.grant()** (3 connections) — `server/game/items/item_grant.py`
- **.has_free_slot()** (3 connections) — `server/game/items/item_grant.py`
- **_no_components()** (3 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **test_a_full_inventory_writes_nothing()** (3 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **test_grant_adds_a_factory_built_item_carried_in_general_inventory()** (3 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **test_grant_keeps_what_the_player_already_carries()** (3 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **UUID** (3 connections)
- **.get()** (2 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **test_an_unknown_prototype_or_no_item_system_writes_nothing()** (2 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **test_no_such_player()** (2 connections) — `server/tests/unit/game/items/test_item_grant.py`
- **UUID** (2 connections)
- **fixture** (1 connections)
- **MonkeyPatch** (1 connections)
- **SimpleNamespace** (1 connections)
- **Giving a player a new item, through the player registry (ADR-029 step 4c-i).…** (1 connections) — `server/game/items/item_grant.py`
- **Creates items in players' inventories (an ItemGiver). ``item_factory`` is a…** (1 connections) — `server/game/items/item_grant.py`
- **True if the player could take one more stack (False for no such player).** (1 connections) — `server/game/items/item_grant.py`
- **Add ``quantity`` of a new ``prototype_id`` item to the player's carried stacks,…** (1 connections) — `server/game/items/item_grant.py`
- **Unit tests for ItemGranter: giving a player a new item through the player…** (1 connections) — `server/tests/unit/game/items/test_item_grant.py`
- *... and 2 more nodes in this community*

## Relationships

- [InventoryService](InventoryService.md) (8 shared connections)
- [FakeDatabase](FakeDatabase.md) (6 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (6 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [item_factory.py](item_factory.py.md) (2 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [resolve_weapon_attack_from_equipped](resolve_weapon_attack_from_equipped.md) (1 shared connections)

## Source Files

- `server/game/items/item_grant.py`
- `server/tests/unit/game/items/test_item_grant.py`

## Audit Trail

- EXTRACTED: 66 (96%)
- INFERRED: 3 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*