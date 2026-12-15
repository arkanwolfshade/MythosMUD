# emit_inventory_updated

> 38 nodes

## Key Concepts

- **emit_inventory_updated()** (26 connections) — `server/services/inventory_websocket_events.py`
- **inventory_websocket_events.py** (20 connections) — `server/services/inventory_websocket_events.py`
- **emit_inventory_snapshot()** (13 connections) — `server/services/inventory_websocket_events.py`
- **test_inventory_websocket_events.py** (12 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **_Owner** (8 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **_InventoryOwner** (6 connections) — `server/services/inventory_websocket_events.py`
- **test_emit_inventory_snapshot_sends_the_committed_stacks()** (5 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **test_emit_inventory_updated_emission_error_is_swallowed()** (5 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **test_emit_inventory_updated_no_connection_manager_is_noop()** (5 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **test_emit_inventory_updated_sends_personal_message()** (5 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **asyncio** (5 connections)
- **_ConnectionManagerLike** (4 connections) — `server/services/inventory_websocket_events.py`
- **_async_attr()** (4 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **UUID** (4 connections)
- **.send_personal_message()** (3 connections) — `server/services/inventory_websocket_events.py`
- **test_emit_inventory_snapshot_no_connection_manager_is_noop()** (3 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **.get_equipped_items()** (2 connections) — `server/services/inventory_websocket_events.py`
- **.get_inventory()** (2 connections) — `server/services/inventory_websocket_events.py`
- **mock_connection_manager()** (2 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **Protocol** (2 connections)
- **.get_equipped_items()** (1 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **.get_inventory()** (1 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **.__init__()** (1 connections) — `server/tests/unit/services/test_inventory_websocket_events.py`
- **fixture** (1 connections)
- **Inventory WebSocket event emission. Pushes the player's current…** (1 connections) — `server/services/inventory_websocket_events.py`
- *... and 13 more nodes in this community*

## Relationships

- [container_endpoints_basic.py](container_endpoints_basic.py.md) (6 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (6 shared connections)
- [bank_commands.py](bank_commands.py.md) (4 shared connections)
- [corpse_lifecycle_service.py](corpse_lifecycle_service.py.md) (3 shared connections)
- [inventory_drop_command.py](inventory_drop_command.py.md) (3 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (3 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (3 shared connections)
- [test_equipment_helpers.py](test_equipment_helpers.py.md) (3 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (3 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)

## Source Files

- `server/services/inventory_websocket_events.py`
- `server/tests/unit/services/test_inventory_websocket_events.py`

## Audit Trail

- EXTRACTED: 95 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*