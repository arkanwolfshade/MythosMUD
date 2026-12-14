"""
Unit tests for async persistence layer: health, container, item, singleton, constants.

Part of split from test_async_persistence.py to satisfy file-nloc limit.
"""

# pyright: reportPrivateUsage=false

# pylint: disable=protected-access  # Reason: Test file - accessing protected members for unit testing
# pylint: disable=redefined-outer-name  # Reason: pytest fixture parameter names must match fixture names

import uuid
from datetime import UTC, datetime
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.async_persistence import (
    PROFESSION_COLUMNS,
    AsyncPersistenceLayer,
)
from server.container.async_persistence_access import get_container_async_persistence
from server.container.bundles.combat import make_stat_adjuster
from server.game.effect_store import PlayerEffects
from server.game.player_registry.player_effects import ADD_EFFECT_SQL, DELETE_EFFECTS_BY_TYPE_SQL
from server.models.player import Player
from server.models.player_snapshot import PlayerSnapshot
from server.services.corruption_service import CorruptionService
from server.services.corruption_tier_cache import corruption_tier_cache
from server.services.player_health_service import PlayerHealthService
from server.tests.fixtures.shared.player_registry import lucidity_registry


def test_validate_and_fix_player_room_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test validate_and_fix_player_room delegates to PlayerRepository."""
    mock_player = MagicMock(spec=Player)
    async_persistence_layer._player_repo.validate_and_fix_player_room = MagicMock(return_value=True)

    result: bool = async_persistence_layer.validate_and_fix_player_room(mock_player)

    assert result is True
    async_persistence_layer._player_repo.validate_and_fix_player_room.assert_called_once_with(mock_player)


@pytest.mark.asyncio
async def test_apply_lucidity_loss_and_gain_use_the_wired_adjuster(async_persistence_layer: AsyncPersistenceLayer):
    """Lucidity lives in player_lucidity: loss and gain are adjustments through the injected LucidityService path."""
    mock_player = MagicMock(spec=Player)
    player_id = uuid.uuid4()
    mock_player.player_id = player_id
    adjuster = AsyncMock()
    async_persistence_layer.set_lucidity_adjuster(adjuster)

    await async_persistence_layer.apply_lucidity_loss(mock_player, 10, "test_source")
    await async_persistence_layer.apply_lucidity_gain(mock_player, 4, "test_source")
    await async_persistence_layer.apply_lucidity_gain(mock_player, 0, "test_source")  # no-op

    assert [call.args for call in adjuster.await_args_list] == [
        (player_id, -10, "test_source"),
        (player_id, 4, "test_source"),
    ]


@pytest.mark.asyncio
async def test_lucidity_change_without_a_wired_adjuster_fails_loudly(async_persistence_layer: AsyncPersistenceLayer):
    mock_player = MagicMock(spec=Player)
    mock_player.player_id = uuid.uuid4()
    async_persistence_layer.set_lucidity_adjuster(None)

    with pytest.raises(RuntimeError, match="not wired"):
        await async_persistence_layer.apply_lucidity_loss(mock_player, 1, "test_source")


@pytest.mark.asyncio
async def test_get_current_lcd_uses_the_wired_reader(async_persistence_layer: AsyncPersistenceLayer):
    player_id = uuid.uuid4()
    read = AsyncMock(return_value=37)
    async_persistence_layer.set_lucidity_reader(read)

    assert await async_persistence_layer.get_current_lcd(player_id) == 37
    read.assert_awaited_once_with(player_id)


@pytest.mark.asyncio
async def test_get_current_lcd_without_a_reader_refuses_rather_than_reading_a_stale_store(
    async_persistence_layer: AsyncPersistenceLayer,
):
    async_persistence_layer.set_lucidity_reader(None)

    with pytest.raises(RuntimeError, match="Lucidity reader not wired"):
        _ = await async_persistence_layer.get_current_lcd(uuid.uuid4())


@pytest.mark.asyncio
async def test_apply_fear_adds_fear_in_one_registry_unit(async_persistence_layer: AsyncPersistenceLayer):
    """Fear changed through the layer is a synchronous player registry unit (ADR-029 step 8c), not an atomic SQL update."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, stats={"current_dp": 20, "max_dp": 20, "fear": 3})
    async_persistence_layer.set_stat_adjuster(make_stat_adjuster(harness.registry))

    await async_persistence_layer.apply_fear(_stored_player(player_id, {}), 5, "test_source")

    assert harness.stats(player_id)["fear"] == 8
    assert harness.db.commits == 1


@pytest.mark.asyncio
async def test_fear_and_occult_without_the_adjuster_refuse(async_persistence_layer: AsyncPersistenceLayer):
    """No fallback to writing stats directly: the registry would not see the change."""
    async_persistence_layer.set_stat_adjuster(None)
    player = _stored_player(uuid.uuid4(), {})

    with pytest.raises(RuntimeError, match="Stat adjuster not wired"):
        await async_persistence_layer.apply_fear(player, 1, "test_source")
    with pytest.raises(RuntimeError, match="Stat adjuster not wired"):
        await async_persistence_layer.gain_occult_knowledge(player, 1, "test_source")


@pytest.mark.asyncio
async def test_adjust_corruption_runs_the_wired_corruption_service(async_persistence_layer: AsyncPersistenceLayer):
    """Corruption changed through the layer goes through CorruptionService on the registry (ADR-029 step 5c)."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, stats={"current_dp": 20, "max_dp": 20, "corruption": 4})
    async_persistence_layer.set_corruption_service(CorruptionService(harness.registry))

    with patch("server.realtime.connection_manager_api.send_game_event", new_callable=AsyncMock):
        result = await async_persistence_layer.adjust_corruption(player_id, 3, reason_code="test_source")

    assert (result.previous_value, result.new_value) == (4, 7)
    assert harness.corruption(player_id) == 7
    assert [row["reason_code"] for row in harness.ledger()] == ["test_source"]
    corruption_tier_cache.clear(player_id)


@pytest.mark.asyncio
async def test_adjust_corruption_without_the_service_refuses(async_persistence_layer: AsyncPersistenceLayer):
    """No fallback to writing stats directly: that would bypass the ledger and the registry."""
    async_persistence_layer.set_corruption_service(None)

    with pytest.raises(RuntimeError, match="Corruption service not wired"):
        _ = await async_persistence_layer.adjust_corruption(uuid.uuid4(), 3, reason_code="test_source")


@pytest.mark.asyncio
async def test_gain_occult_knowledge_starts_from_zero_in_one_registry_unit(
    async_persistence_layer: AsyncPersistenceLayer,
):
    """A player with no occult knowledge yet gets the amount; the change is one registry unit (ADR-029 step 8c)."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, stats={"current_dp": 20, "max_dp": 20})
    async_persistence_layer.set_stat_adjuster(make_stat_adjuster(harness.registry))

    await async_persistence_layer.gain_occult_knowledge(_stored_player(player_id, {}), 7, "test_source")

    assert harness.stats(player_id)["occult_knowledge"] == 7
    assert harness.db.commits == 1


def _stored_player(player_id: uuid.UUID, stats: dict[str, object]) -> PlayerSnapshot:
    return PlayerSnapshot(player_id=str(player_id), user_id=str(uuid.uuid4()), name="Healthy", stats=stats)


@pytest.mark.asyncio
async def test_damage_and_heal_run_the_wired_health_service(async_persistence_layer: AsyncPersistenceLayer):
    """DP changed through the layer goes through PlayerHealthService on the registry (ADR-029 step 6a), and the
    caller's Player copy gets the new value too (the status-effect tick publishes from it)."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, stats={"current_dp": 20, "max_dp": 20})
    async_persistence_layer.set_health_service(PlayerHealthService(harness.registry))
    player = _stored_player(player_id, {"current_dp": 20, "max_dp": 20})

    await async_persistence_layer.damage_player(player, 15, "physical")
    assert harness.stats(player_id)["current_dp"] == 5
    assert player.get_stats()["current_dp"] == 5

    await async_persistence_layer.heal_player(player, 30)  # capped at max DP
    assert harness.stats(player_id)["current_dp"] == 20
    assert player.get_stats()["current_dp"] == 20
    assert harness.db.executed, "each change commits (sync)"


@pytest.mark.asyncio
async def test_damage_without_the_health_service_refuses(async_persistence_layer: AsyncPersistenceLayer):
    """No fallback to writing stats directly: upsert_player no longer writes an existing player's DP."""
    async_persistence_layer.set_health_service(None)

    with pytest.raises(RuntimeError, match="Health service not wired"):
        await async_persistence_layer.damage_player(_stored_player(uuid.uuid4(), {"current_dp": 20}), 3)


@pytest.mark.asyncio
async def test_adding_and_removing_effects_run_the_wired_effects_service(
    async_persistence_layer: AsyncPersistenceLayer,
):
    """Spells and the login ward add effects through the layer; they land on the registry as sync units (step 6d)."""
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None})
    async_persistence_layer.set_effects_service(PlayerEffects(harness.registry))

    effect_id = await async_persistence_layer.add_player_effect(
        player_id, "blinded", "spell", 20, {"intensity": 3, "source": "spell:evil_eye"}
    )
    assert any(statement is ADD_EFFECT_SQL for statement in harness.db.statements)
    assert [params["effect_id"] for params in harness.db.executed if params and "effect_id" in params] == [effect_id]
    assert harness.db.commits == 1


@pytest.mark.asyncio
async def test_removing_effects_by_type_returns_how_many_the_player_had(
    async_persistence_layer: AsyncPersistenceLayer,
):
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None})
    async_persistence_layer.set_effects_service(PlayerEffects(harness.registry))
    _ = await async_persistence_layer.add_player_effect(player_id, "blinded", "spell", 20)
    # This registry keeps the player resident, so the second unit sees the effect the first one added.
    removed = await async_persistence_layer.remove_player_effects_by_type(player_id, "blinded")

    assert removed == 1
    assert any(statement is DELETE_EFFECTS_BY_TYPE_SQL for statement in harness.db.statements)


@pytest.mark.asyncio
async def test_effects_without_the_effects_service_refuse(async_persistence_layer: AsyncPersistenceLayer):
    """No fallback to writing the rows directly: the registry is the only writer of a player's effects."""
    async_persistence_layer.set_effects_service(None)

    with pytest.raises(RuntimeError, match="Effects service not wired"):
        _ = await async_persistence_layer.add_player_effect(uuid.uuid4(), "blinded", "spell", 20)


@pytest.mark.asyncio
async def test_the_effect_candidates_come_from_the_effect_repository(async_persistence_layer: AsyncPersistenceLayer):
    online = [uuid.uuid4(), uuid.uuid4()]
    async_persistence_layer._player_effect_repo.player_ids_with_active_effects = AsyncMock(return_value=[online[1]])

    assert await async_persistence_layer.get_player_ids_with_effects(online) == [online[1]]
    async_persistence_layer._player_effect_repo.player_ids_with_active_effects.assert_awaited_once_with(online)


@pytest.mark.asyncio
async def test_create_container_with_params(async_persistence_layer: AsyncPersistenceLayer):
    """Test create_container with ContainerCreateParams."""
    from server.persistence.container_create_params import ContainerCreateParams

    params = ContainerCreateParams(
        owner_id=uuid.uuid4(),
        room_id="test_room",
        capacity_slots=10,
    )
    mock_container = {"container_id": str(uuid.uuid4())}
    async_persistence_layer._container_repo.create_container = AsyncMock(return_value=mock_container)

    result = await async_persistence_layer.create_container("room", params=params)

    assert result == mock_container
    async_persistence_layer._container_repo.create_container.assert_awaited_once_with("room", params)


@pytest.mark.asyncio
async def test_create_container_with_kwargs(async_persistence_layer: AsyncPersistenceLayer):
    """Test create_container with kwargs (backward compatibility)."""
    from server.persistence.container_create_params import ContainerCreateParams

    mock_container = {"container_id": str(uuid.uuid4())}
    async_persistence_layer._container_repo.create_container = AsyncMock(return_value=mock_container)

    result = await async_persistence_layer.create_container(
        "room",
        owner_id=uuid.uuid4(),
        room_id="test_room",
        capacity_slots=10,
    )

    assert result == mock_container
    call_args = async_persistence_layer._container_repo.create_container.call_args
    assert call_args[0][0] == "room"
    assert isinstance(call_args[0][1], ContainerCreateParams)


@pytest.mark.asyncio
async def test_get_container_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_container delegates to ContainerRepository."""
    container_id = uuid.uuid4()
    mock_container = {"container_id": str(container_id)}
    async_persistence_layer._container_repo.get_container = AsyncMock(return_value=mock_container)

    result = await async_persistence_layer.get_container(container_id)

    assert result == mock_container
    async_persistence_layer._container_repo.get_container.assert_awaited_once_with(container_id)


@pytest.mark.asyncio
async def test_get_containers_by_room_id_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_containers_by_room_id delegates to ContainerRepository."""
    mock_containers: list[dict[str, object]] = [
        {"container_id": str(uuid.uuid4())},
        {"container_id": str(uuid.uuid4())},
    ]
    async_persistence_layer._container_repo.get_containers_by_room_id = AsyncMock(return_value=mock_containers)

    result = await async_persistence_layer.get_containers_by_room_id("test_room")

    assert result == mock_containers
    async_persistence_layer._container_repo.get_containers_by_room_id.assert_awaited_once_with("test_room")


@pytest.mark.asyncio
async def test_get_bank_container_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_bank_container delegates to ContainerRepository."""
    owner_id = uuid.uuid4()
    mock_box: dict[str, object] = {"container_id": str(uuid.uuid4()), "source_type": "bank"}
    async_persistence_layer._container_repo.get_bank_container = AsyncMock(return_value=mock_box)

    assert await async_persistence_layer.get_bank_container(owner_id) == mock_box
    async_persistence_layer._container_repo.get_bank_container.assert_awaited_once_with(owner_id)

    async_persistence_layer._container_repo.get_bank_container = AsyncMock(return_value=None)
    assert await async_persistence_layer.get_bank_container(owner_id) is None


@pytest.mark.asyncio
async def test_get_containers_by_entity_id_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_containers_by_entity_id delegates to ContainerRepository."""
    entity_id = uuid.uuid4()
    mock_containers: list[dict[str, object]] = [{"container_id": str(uuid.uuid4())}]
    async_persistence_layer._container_repo.get_containers_by_entity_id = AsyncMock(return_value=mock_containers)

    result = await async_persistence_layer.get_containers_by_entity_id(entity_id)

    assert result == mock_containers
    async_persistence_layer._container_repo.get_containers_by_entity_id.assert_awaited_once_with(entity_id)


@pytest.mark.asyncio
async def test_update_container_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test update_container delegates to ContainerRepository."""
    container_id = uuid.uuid4()
    items_json: list[dict[str, object]] = [{"item_id": "test_item"}]
    mock_container = {"container_id": str(container_id), "items": items_json}
    async_persistence_layer._container_repo.update_container = AsyncMock(return_value=mock_container)

    result = await async_persistence_layer.update_container(container_id, items_json=items_json, lock_state="locked")

    assert result == mock_container
    async_persistence_layer._container_repo.update_container.assert_awaited_once_with(
        container_id, items_json, "locked", None, None
    )


@pytest.mark.asyncio
async def test_update_container_delegates_capacity(async_persistence_layer: AsyncPersistenceLayer):
    """capacity_slots (room furniture refresh) is passed through to ContainerRepository."""
    container_id = uuid.uuid4()
    repo_update = AsyncMock(return_value={"container_id": str(container_id)})
    async_persistence_layer._container_repo.update_container = repo_update

    _ = await async_persistence_layer.update_container(container_id, capacity_slots=200)

    repo_update.assert_awaited_once_with(container_id, None, None, None, 200)


@pytest.mark.asyncio
async def test_get_decayed_containers_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_decayed_containers delegates to ContainerRepository."""
    current_time = datetime.now(UTC)
    mock_containers: list[dict[str, object]] = [{"container_id": str(uuid.uuid4())}]
    async_persistence_layer._container_repo.get_decayed_containers = AsyncMock(return_value=mock_containers)

    result = await async_persistence_layer.get_decayed_containers(current_time)

    assert result == mock_containers
    async_persistence_layer._container_repo.get_decayed_containers.assert_awaited_once_with(current_time)


@pytest.mark.asyncio
async def test_get_decayed_containers_none_time(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_decayed_containers with None time."""
    mock_containers: list[dict[str, object]] = []
    async_persistence_layer._container_repo.get_decayed_containers = AsyncMock(return_value=mock_containers)

    result = await async_persistence_layer.get_decayed_containers(None)

    assert result == mock_containers
    async_persistence_layer._container_repo.get_decayed_containers.assert_awaited_once_with(None)


@pytest.mark.asyncio
async def test_delete_container_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test delete_container delegates to ContainerRepository."""
    container_id = uuid.uuid4()
    async_persistence_layer._container_repo.delete_container = AsyncMock(return_value=True)

    result = await async_persistence_layer.delete_container(container_id)

    assert result is True
    async_persistence_layer._container_repo.delete_container.assert_awaited_once_with(container_id)


@pytest.mark.asyncio
async def test_create_item_instance_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test create_item_instance delegates to ItemRepository."""
    async_persistence_layer._item_repo.create_item_instance = AsyncMock()

    await async_persistence_layer.create_item_instance(
        "item_instance_1",
        "prototype_1",
        {"owner_type": "room", "owner_id": "room_1"},
    )

    async_persistence_layer._item_repo.create_item_instance.assert_awaited_once()


@pytest.mark.asyncio
async def test_ensure_item_instance_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test ensure_item_instance delegates to ItemRepository."""
    async_persistence_layer._item_repo.ensure_item_instance = AsyncMock()

    await async_persistence_layer.ensure_item_instance(
        "item_instance_1",
        "prototype_1",
        owner_type="room",
    )

    async_persistence_layer._item_repo.ensure_item_instance.assert_awaited_once()


@pytest.mark.asyncio
async def test_item_instance_exists_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test item_instance_exists delegates to ItemRepository."""
    async_persistence_layer._item_repo.item_instance_exists = AsyncMock(return_value=True)

    result = await async_persistence_layer.item_instance_exists("item_instance_1")

    assert result is True
    async_persistence_layer._item_repo.item_instance_exists.assert_awaited_once_with("item_instance_1")


def test_get_container_async_persistence_returns_container_instance():
    """Test get_container_async_persistence returns the container's live instance."""
    with patch("server.container.ApplicationContainer.get_instance") as mock_get_instance:
        mock_persistence: MagicMock = MagicMock()
        mock_container: MagicMock = MagicMock()
        mock_container.async_persistence = mock_persistence
        mock_get_instance.return_value = mock_container

        result = get_container_async_persistence()

        assert result is mock_persistence


def test_get_container_async_persistence_raises_when_not_initialized():
    """Test get_container_async_persistence raises RuntimeError, not a silent None, when the
    container hasn't finished wiring async_persistence yet."""
    with patch("server.container.ApplicationContainer.get_instance") as mock_get_instance:
        mock_container = MagicMock()
        mock_container.async_persistence = None
        mock_get_instance.return_value = mock_container

        with pytest.raises(RuntimeError, match="AsyncPersistenceLayer not initialized"):
            _ = get_container_async_persistence()


def test_profession_columns_constant():
    """Test PROFESSION_COLUMNS constant is defined."""
    assert isinstance(PROFESSION_COLUMNS, str)
    assert len(PROFESSION_COLUMNS) > 0
    assert "id" in PROFESSION_COLUMNS


@pytest.mark.asyncio
async def test_soft_delete_player_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test soft_delete_player delegates to PlayerRepository."""
    player_id = uuid.uuid4()
    async_persistence_layer._player_repo.soft_delete_player = AsyncMock(return_value=True)

    result = await async_persistence_layer.soft_delete_player(player_id)

    assert result is True
    async_persistence_layer._player_repo.soft_delete_player.assert_awaited_once_with(player_id)


@pytest.mark.asyncio
async def test_get_player_by_user_id_delegates(async_persistence_layer: AsyncPersistenceLayer):
    """Test get_player_by_user_id delegates to PlayerRepository."""
    async_persistence_layer._ensure_room_cache_loaded = AsyncMock()
    user_id = str(uuid.uuid4())
    mock_player = MagicMock(spec=Player)
    async_persistence_layer._player_repo.get_player_by_user_id = AsyncMock(return_value=mock_player)

    result = await async_persistence_layer.get_player_by_user_id(user_id)

    assert result == mock_player
    async_persistence_layer._player_repo.get_player_by_user_id.assert_awaited_once_with(user_id)
