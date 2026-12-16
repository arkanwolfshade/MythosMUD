"""The per-tick death prefilter: players whose DP is not clearly above zero (ADR-029 step 9e-8)."""

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from server.database import get_session_maker
from server.exceptions import DatabaseError
from server.models.player_snapshot import PlayerSnapshot
from server.persistence.repositories.player_repository_mappers import row_to_player
from server.utils.error_logging import log_and_raise

# get_players_not_clearly_alive() (db/procedures/players.sql) returns every player whose stats.current_dp is NOT a JSON
# number > 0 -- normally no rows. It is a deliberate superset of "dead or mortally wounded" (odd stored values come back
# too), so the callers' predicates (Player.is_dead / is_mortally_wounded, via coerce_int) keep the final say.
# ADR-015: explicit column list. The procedure has no inventory join, so the two inventory columns are NULL here.
_NOT_CLEARLY_ALIVE_SQL = text(
    """
    SELECT player_id, user_id, name, inventory, current_room_id, respawn_room_id, experience_points, level,
           is_admin, profession_id, created_at, last_active, stats, is_deleted, deleted_at, tutorial_instance_id,
           player_flags,
           NULL::text AS inventory_json, NULL::text AS equipped_json
    FROM get_players_not_clearly_alive()
    """
)


async def fetch_players_not_clearly_alive() -> list[PlayerSnapshot]:
    """The players the death tick has to look at; each row is mapped onto a Player (no room repair, no inventory)."""
    try:
        async with get_session_maker()() as session:
            result = await session.execute(_NOT_CLEARLY_ALIVE_SQL)
            return [row_to_player(row) for row in result.fetchall()]
    except (DatabaseError, SQLAlchemyError) as e:
        log_and_raise(
            DatabaseError,
            f"Database error listing players that are not clearly alive: {e}",
            operation="get_players_not_clearly_alive",
            details={"error": str(e)},
            user_friendly="Failed to retrieve players",
        )
