# test_connection_state_machine.py

> 27 nodes

## Key Concepts

- **test_connection_state_machine.py** (39 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_can_attempt_connection_circuit_open()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_can_attempt_connection_connected()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_can_attempt_connection_connecting()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_can_attempt_connection_reconnecting()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_connected_successfully_from_reconnecting()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_degrade()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_disconnect_from_connected()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_get_stats()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_get_stats_no_error()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_get_stats_with_error()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_last_connected_time_set()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_last_error_set()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **test_reconnect_attempts_increment()** (3 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test can_attempt_connection() returns False when connected.** (2 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Unit tests for connection state machine. Tests the NATSConnectionStateMachine…** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test disconnect() transition from connected to disconnected.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test degrade() transition from connected to degraded.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test can_attempt_connection() returns True when connecting.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test can_attempt_connection() returns True when reconnecting.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test get_stats() returns comprehensive statistics.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test get_stats() includes error information when set.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test get_stats() handles None error.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test reconnect_attempts increments on connection failures.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- **Test last_connected_time is set on successful connection.** (1 connections) — `server/tests/unit/realtime/test_connection_state_machine.py`
- *... and 2 more nodes in this community*

## Relationships

- [NATSConnectionStateMachine](NATSConnectionStateMachine.md) (14 shared connections)
- [ConnectionEvent](ConnectionEvent.md) (2 shared connections)
- [test_should_open_circuit_at_threshold](test_should_open_circuit_at_threshold.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [test_disconnect_from_degraded](test_disconnect_from_degraded.md) (1 shared connections)
- [test_start_reconnect](test_start_reconnect.md) (1 shared connections)
- [test_recover](test_recover.md) (1 shared connections)
- [test_open_circuit](test_open_circuit.md) (1 shared connections)
- [test_close_circuit](test_close_circuit.md) (1 shared connections)
- [test_can_attempt_connection_disconnected](test_can_attempt_connection_disconnected.md) (1 shared connections)
- [test_should_open_circuit_under_threshold](test_should_open_circuit_under_threshold.md) (1 shared connections)
- [test_nats_connection_state_machine_init](test_nats_connection_state_machine_init.md) (1 shared connections)

## Source Files

- `server/tests/unit/realtime/test_connection_state_machine.py`

## Audit Trail

- EXTRACTED: 65 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*