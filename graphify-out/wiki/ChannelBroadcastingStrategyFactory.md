# ChannelBroadcastingStrategyFactory

> 15 nodes

## Key Concepts

- **ChannelBroadcastingStrategyFactory** (12 connections) — `server/realtime/channel_broadcasting_strategies.py`
- **test_private_room_strategy_delivers_to_the_target_alone_on_its_own_channel()** (5 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **test_channel_broadcasting_strategy_factory_get_strategy_unknown()** (4 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **.register_strategy()** (3 connections) — `server/realtime/channel_broadcasting_strategies.py`
- **test_channel_broadcasting_strategy_factory_init()** (3 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **test_channel_broadcasting_strategy_factory_register_strategy()** (3 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **test_global_channel_strategy_factory_instance()** (3 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **parametrize** (1 connections)
- **Factory for creating channel broadcasting strategies.** (1 connections) — `server/realtime/channel_broadcasting_strategies.py`
- **Register a new strategy for a channel type. Args: channel_type: Channel type to…** (1 connections) — `server/realtime/channel_broadcasting_strategies.py`
- **Test ChannelBroadcastingStrategyFactory.__init__() initializes with default…** (1 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **Test ChannelBroadcastingStrategyFactory.get_strategy() returns…** (1 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **Test ChannelBroadcastingStrategyFactory.register_strategy() registers new…** (1 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **Test global channel_strategy_factory instance exists.** (1 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`
- **A private NPC say or emote (#1103, #1107) reaches one player, dampened as what…** (1 connections) — `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`

## Relationships

- [test_channel_broadcasting_strategies.py](test_channel_broadcasting_strategies.py.md) (7 shared connections)
- [channel_broadcasting_strategies.py](channel_broadcasting_strategies.py.md) (3 shared connections)
- [RoomBasedChannelStrategy](RoomBasedChannelStrategy.md) (1 shared connections)
- [WhisperChannelStrategy](WhisperChannelStrategy.md) (1 shared connections)
- [User](User.md) (1 shared connections)

## Source Files

- `server/realtime/channel_broadcasting_strategies.py`
- `server/tests/unit/realtime/test_channel_broadcasting_strategies.py`

## Audit Trail

- EXTRACTED: 24 (89%)
- INFERRED: 3 (11%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*