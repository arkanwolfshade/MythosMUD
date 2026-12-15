# CombatConfigurationService

> 31 nodes

## Key Concepts

- **CombatConfigurationService** (18 connections) — `server/services/combat_configuration_service.py`
- **.get_combat_configuration_for_scope()** (7 connections) — `server/services/combat_configuration_service.py`
- **get_combat_configuration()** (7 connections) — `server/services/combat_configuration_service.py`
- **.__init__()** (7 connections) — `server/services/combat_monitoring_service.py`
- **.get_combat_settings_summary()** (6 connections) — `server/services/combat_configuration_service.py`
- **.validate_configuration()** (6 connections) — `server/services/combat_configuration_service.py`
- **.is_combat_available()** (5 connections) — `server/services/combat_configuration_service.py`
- **get_combat_config()** (5 connections) — `server/services/combat_configuration_service.py`
- **Any** (5 connections)
- **.get_active_overrides()** (4 connections) — `server/services/combat_configuration_service.py`
- **.__init__()** (4 connections) — `server/services/combat_configuration_service.py`
- **.to_dict()** (3 connections) — `server/services/combat_configuration_service.py`
- **.get_combat_configuration()** (3 connections) — `server/services/combat_configuration_service.py`
- **.refresh_configuration()** (3 connections) — `server/services/combat_configuration_service.py`
- **.clear_all_overrides()** (2 connections) — `server/services/combat_configuration_service.py`
- **.clear_cache()** (2 connections) — `server/services/combat_configuration_service.py`
- **Initialize the combat configuration service.** (1 connections) — `server/services/combat_configuration_service.py`
- **Get current combat configuration. Returns: CombatConfiguration: Current combat…** (1 connections) — `server/services/combat_configuration_service.py`
- **Get combat configuration for a specific scope. Args: scope: Configuration scope…** (1 connections) — `server/services/combat_configuration_service.py`
- **Clear all configuration overrides.** (1 connections) — `server/services/combat_configuration_service.py`
- **Get all active configuration overrides. Returns: Dict[str, Dict[str, Any]]:…** (1 connections) — `server/services/combat_configuration_service.py`
- **Validate combat configuration. Args: config: Optional configuration to validate…** (1 connections) — `server/services/combat_configuration_service.py`
- **Check if combat is available for a specific player/room. Args: player_id:…** (1 connections) — `server/services/combat_configuration_service.py`
- **Get summary of combat settings for monitoring. Returns: Dict[str, Any]: Combat…** (1 connections) — `server/services/combat_configuration_service.py`
- **Refresh configuration from source.** (1 connections) — `server/services/combat_configuration_service.py`
- *... and 6 more nodes in this community*

## Relationships

- [combat_configuration_service.py](combat_configuration_service.py.md) (9 shared connections)
- [TestCombatConfiguration](TestCombatConfiguration.md) (6 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [TestCombatConfigurationService](TestCombatConfigurationService.md) (2 shared connections)
- [FeatureFlagService](FeatureFlagService.md) (2 shared connections)
- [test_combat_monitoring_service.py](test_combat_monitoring_service.py.md) (2 shared connections)
- [CombatMonitoringService](CombatMonitoringService.md) (1 shared connections)
- [deque](deque.md) (1 shared connections)

## Source Files

- `server/services/combat_configuration_service.py`
- `server/services/combat_monitoring_service.py`

## Audit Trail

- EXTRACTED: 62 (97%)
- INFERRED: 2 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*