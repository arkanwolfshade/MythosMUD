# CatatoniaObserverProtocol

> 57 nodes

## Key Concepts

- **CatatoniaObserverProtocol** (33 connections) — `server/services/lucidity_helpers.py`
- **test_lucidity_trigger_handlers.py** (20 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **lucidity_trigger_handlers.py** (14 connections) — `server/services/lucidity_trigger_handlers.py`
- **announce_catatonia_transition()** (13 connections) — `server/services/lucidity_trigger_handlers.py`
- **UUID** (13 connections)
- **asyncio** (11 connections)
- **.announce()** (10 connections) — `server/services/lucidity_service.py`
- **handle_delirium_and_sanitarium_triggers()** (10 connections) — `server/services/lucidity_trigger_handlers.py`
- **handle_delirium_trigger()** (9 connections) — `server/services/lucidity_trigger_handlers.py`
- **handle_sanitarium_trigger()** (8 connections) — `server/services/lucidity_trigger_handlers.py`
- **_RecordingLogger** (7 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_a_command_owned_exit_sends_no_success()** (6 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_entering_catatonia_is_logged_at_debug_not_warning()** (6 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_the_delirium_threshold_is_logged_at_debug_not_warning()** (5 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **UUID** (5 connections)
- **UUID** (5 connections)
- **.on_catatonia_cleared()** (4 connections) — `server/services/lucidity_helpers.py`
- **.on_catatonia_entered()** (4 connections) — `server/services/lucidity_helpers.py`
- **lucidity_event_source()** (4 connections) — `server/services/lucidity_helpers.py`
- **.__init__()** (4 connections) — `server/services/lucidity_service.py`
- **test_entering_catatonia_tells_the_observer_and_the_player()** (4 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_handle_delirium_and_sanitarium_triggers_combined()** (4 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_handle_delirium_trigger_debounced()** (4 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_handle_delirium_trigger_sends_event()** (4 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- **test_handle_delirium_trigger_skips_when_not_crossing_threshold()** (4 connections) — `server/tests/unit/services/test_lucidity_trigger_handlers.py`
- *... and 32 more nodes in this community*

## Relationships

- [LucidityService](LucidityService.md) (15 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (4 shared connections)
- [rescue_commands.py](rescue_commands.py.md) (3 shared connections)
- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (2 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (2 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [test_active_lucidity_service.py](test_active_lucidity_service.py.md) (1 shared connections)
- [test_passive_lucidity_flux_service.py](test_passive_lucidity_flux_service.py.md) (1 shared connections)
- [debrief_command.py](debrief_command.py.md) (1 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (1 shared connections)

## Source Files

- `server/services/lucidity_helpers.py`
- `server/services/lucidity_service.py`
- `server/services/lucidity_trigger_handlers.py`
- `server/tests/unit/services/test_lucidity_trigger_handlers.py`

## Audit Trail

- EXTRACTED: 140 (93%)
- INFERRED: 11 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*