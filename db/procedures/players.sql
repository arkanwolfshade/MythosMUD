-- Requires -v schema_name=<target_schema> (e.g. mythos_unit, mythos_dev).
-- Apply with: psql -d <db> -v schema_name=<schema> -f players.sql
--
-- Python maps these rows to Player domain objects.

-- ADR-029 step 3b-ii dropped players.status_effects. CREATE OR REPLACE cannot change a RETURNS TABLE, so the
-- row readers are dropped and recreated; upsert_player lost p_status_effects, so its old signature is dropped too.
DROP FUNCTION IF EXISTS :schema_name.get_player_by_id(uuid); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.get_player_by_name(text); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.get_players_by_user_id(uuid); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.get_active_players_by_user_id(uuid); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.list_players(); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.get_players_in_room(text); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.get_players_batch(uuid[]); -- noqa: PRS
-- ADR-029 step 6a replaced update_player_row's per-column parameters with p_changes (changed columns only). A new
-- signature would be an overload, so drop the old one.
DROP PROCEDURE IF EXISTS :schema_name.update_player_row( -- noqa: PRS
    uuid, character varying, character varying, character varying, integer, integer, integer, bigint,
    timestamp with time zone, jsonb, boolean, timestamp with time zone, character varying
);
DROP FUNCTION IF EXISTS :schema_name.get_players_not_clearly_alive(); -- noqa: PRS
DROP PROCEDURE IF EXISTS :schema_name.upsert_player( -- noqa: PRS
    uuid, uuid, character varying, text, text, character varying, character varying, integer, integer, integer,
    bigint, timestamp with time zone, timestamp with time zone, jsonb, boolean, timestamp with time zone,
    character varying, text, text
);

-- get_player_by_id: fetch single player by UUID (includes inventory)
CREATE OR REPLACE FUNCTION :schema_name.get_player_by_id(p_id UUID) -- noqa: PRS
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id
    WHERE p.player_id = p_id;
END;
$$;

-- get_player_id_by_name: the id of the active character called p_name (case-insensitive, excludes deleted), or NULL.
-- The player registry resolves a name with this, then loads the player by id (ADR-029 step 9b).
CREATE OR REPLACE FUNCTION :schema_name.get_player_id_by_name(p_name TEXT)
RETURNS uuid
LANGUAGE plpgsql
STABLE
AS $$
DECLARE
    v_player_id uuid;
BEGIN
    SELECT p.player_id INTO v_player_id FROM players p WHERE LOWER(p.name) = LOWER(p_name) AND p.is_deleted = false;
    RETURN v_player_id;
END;
$$;

-- get_player_by_name: fetch active player by name (case-insensitive, excludes deleted)
CREATE OR REPLACE FUNCTION :schema_name.get_player_by_name(p_name TEXT)
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id
    WHERE LOWER(p.name) = LOWER(p_name)
      AND p.is_deleted = false;
END;
$$;

-- get_players_by_user_id: fetch all players for a user (including deleted)
CREATE OR REPLACE FUNCTION :schema_name.get_players_by_user_id(p_user_id UUID)
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id
    WHERE p.user_id = p_user_id;
END;
$$;

-- get_active_players_by_user_id: fetch active (non-deleted) players for a user
CREATE OR REPLACE FUNCTION :schema_name.get_active_players_by_user_id(p_user_id UUID)
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id
    WHERE p.user_id = p_user_id
      AND p.is_deleted = false;
END;
$$;

-- list_players: fetch all players
CREATE OR REPLACE FUNCTION :schema_name.list_players()
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id;
END;
$$;

-- get_players_in_room: fetch players in a room
CREATE OR REPLACE FUNCTION :schema_name.get_players_in_room(p_room_id TEXT)
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id
    WHERE p.current_room_id = p_room_id;
END;
$$;

-- get_players_batch: fetch multiple players by IDs
CREATE OR REPLACE FUNCTION :schema_name.get_players_batch(p_ids UUID[])
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer,
    inventory_json text,
    equipped_json text
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags,
        COALESCE(pi.inventory_json, '[]'),
        COALESCE(pi.equipped_json, '{}')
    FROM players p
    LEFT JOIN player_inventories pi ON pi.player_id = p.player_id
    WHERE p.player_id = ANY(p_ids);
END;
$$;

-- get_players_not_clearly_alive: players whose stats.current_dp is NOT a JSON number > 0.
-- Per-tick prefilter for the death / bleed-out checks (PlayerDeathService.get_dead_players and
-- get_mortally_wounded_players): in the normal case every player is healthy and this returns no rows.
-- Deliberately a SUPERSET of "dead or mortally wounded" -- missing, null, string and other odd stored
-- values are returned too, so the Python predicates (Player.is_dead / is_mortally_wounded, which
-- coerce via coerce_int) keep the final say. Returns the 16 columns of the players table (no inventory
-- join) because the caller maps them onto session-attached Player entities via select().from_statement().
CREATE OR REPLACE FUNCTION :schema_name.get_players_not_clearly_alive()
RETURNS TABLE (
    player_id uuid,
    user_id uuid,
    name character varying(50),
    inventory text,
    current_room_id character varying(255),
    respawn_room_id character varying(100),
    experience_points integer,
    level integer,
    is_admin integer,
    profession_id bigint,
    created_at timestamp with time zone,
    last_active timestamp with time zone,
    stats jsonb,
    is_deleted boolean,
    deleted_at timestamp with time zone,
    tutorial_instance_id character varying(255),
    player_flags integer
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        p.player_id,
        p.user_id,
        p.name,
        p.inventory,
        p.current_room_id,
        p.respawn_room_id,
        p.experience_points,
        p.level,
        p.is_admin,
        p.profession_id,
        p.created_at,
        p.last_active,
        p.stats,
        p.is_deleted,
        p.deleted_at,
        p.tutorial_instance_id,
        p.player_flags
    FROM players p
    -- The CASE guards the numeric cast: Postgres may evaluate AND operands in any order, so a bare
    -- (stats->>'current_dp')::numeric could throw on a row holding a string.
    WHERE NOT COALESCE(
        CASE WHEN jsonb_typeof(p.stats->'current_dp') = 'number'
             THEN (p.stats->>'current_dp')::numeric > 0
        END,
        false
    );
END;
$$;

-- update_player_current_room saved the room-validation fix; the player registry's loader repairs it since step 8d.
DROP FUNCTION IF EXISTS :schema_name.update_player_current_room(uuid, character varying); -- noqa: PRS

-- update_player_last_active was last_active's own write; the player registry writes it since ADR-029 step 8c-ii.
DROP FUNCTION IF EXISTS :schema_name.update_player_last_active(uuid, timestamp with time zone); -- noqa: PRS

-- soft_delete_player: set is_deleted=true, deleted_at=now()
-- Idempotent: a repeat call against an already-deleted row no-ops (returns false) rather
-- than reporting success again -- see issue #777.
CREATE OR REPLACE FUNCTION :schema_name.soft_delete_player(p_id UUID)
RETURNS BOOLEAN
LANGUAGE plpgsql
AS $$
DECLARE
    v_updated integer;
BEGIN
    UPDATE players
    SET is_deleted = true, deleted_at = now()
    WHERE player_id = p_id
      AND is_deleted = false;
    GET DIAGNOSTICS v_updated = ROW_COUNT;
    RETURN v_updated > 0;
END;
$$;

-- player_is_deleted: cheap single-column read used by save_player's stale-object guard
-- (issue #777) to avoid resurrecting a soft-deleted row via upsert_player. Returns NULL
-- for a non-existent player id -- callers must treat only TRUE as "deleted".
-- plpgsql (not LANGUAGE sql) to match every other function in this file: a plain SQL
-- function body is parsed and bound to "players" at CREATE FUNCTION time, which fails
-- unless the applying session's search_path already resolves the target schema.
CREATE OR REPLACE FUNCTION :schema_name.player_is_deleted(p_id UUID)
RETURNS BOOLEAN
LANGUAGE plpgsql
STABLE
AS $$
DECLARE
    v_deleted boolean;
BEGIN
    SELECT is_deleted INTO v_deleted FROM players WHERE player_id = p_id;
    RETURN v_deleted;
END;
$$;

-- clear_player_inventory and update_player_health were whole-row-adjacent writers with no callers left: the player
-- registry writes a player's inventory and DP (ADR-029 step 9a).
DROP FUNCTION IF EXISTS :schema_name.clear_player_inventory(uuid); -- noqa: PRS
DROP FUNCTION IF EXISTS :schema_name.update_player_health(uuid, integer); -- noqa: PRS

-- delete_player: hard delete player and inventory
CREATE OR REPLACE FUNCTION :schema_name.delete_player(p_id UUID)
RETURNS BOOLEAN
LANGUAGE plpgsql
AS $$
DECLARE
    v_deleted integer;
BEGIN
    DELETE FROM player_inventories WHERE player_id = p_id;
    DELETE FROM players WHERE player_id = p_id;
    GET DIAGNOSTICS v_deleted = ROW_COUNT;
    RETURN v_deleted > 0;
END;
$$;

-- upsert_player: insert or update player and player_inventories
-- All params required for full upsert; Python prepares data before calling.
-- The inventory params (p_inventory, p_inventory_json, p_equipped_json) are written only when the player is new:
-- after that only the player registry writes them (update_player_inventory, ADR-029 step 4c-iii), so a save of a
-- copy loaded before a registry inventory commit cannot write the old stacks back. Likewise the stats keys only the
-- registry writes (corruption since step 5c; DP and the death room since step 6a; MP since step 6b): a save keeps
-- the stored values, and never brings back a key the registry removed. XP and level are the registry's too (step 7b):
-- an update leaves experience_points and level as stored. Fear and occult knowledge too (step 8c-i). Since step
-- 8c-ii every column the registry writes is kept on update too (room, respawn room, admin status, last_active,
-- tutorial instance) as is posture (the stats key position): only character creation still calls this.
CREATE OR REPLACE PROCEDURE :schema_name.upsert_player(
    p_player_id UUID,
    p_user_id UUID,
    p_name VARCHAR(50),
    p_inventory TEXT,
    p_current_room_id VARCHAR(255),
    p_respawn_room_id VARCHAR(100),
    p_experience_points INT,
    p_level INT,
    p_is_admin INT,
    p_profession_id BIGINT,
    p_created_at TIMESTAMP WITH TIME ZONE,
    p_last_active TIMESTAMP WITH TIME ZONE,
    p_stats JSONB,
    p_is_deleted BOOLEAN,
    p_deleted_at TIMESTAMP WITH TIME ZONE,
    p_tutorial_instance_id VARCHAR(255),
    p_inventory_json TEXT,
    p_equipped_json TEXT
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO players (
        player_id, user_id, name, inventory,
        current_room_id, respawn_room_id, experience_points, level, is_admin,
        profession_id, created_at, last_active, stats, is_deleted, deleted_at,
        tutorial_instance_id
    ) VALUES (
        p_player_id, p_user_id, p_name, p_inventory,
        p_current_room_id, p_respawn_room_id, p_experience_points, p_level, p_is_admin,
        p_profession_id, p_created_at, p_last_active, p_stats, p_is_deleted, p_deleted_at,
        p_tutorial_instance_id
    )
    ON CONFLICT (player_id) DO UPDATE SET
        user_id = EXCLUDED.user_id,
        name = EXCLUDED.name,
        profession_id = EXCLUDED.profession_id,
        stats = (
            EXCLUDED.stats - ARRAY[
                'corruption', 'current_dp', 'magic_points', 'death_room_id', 'death_location', 'fear',
                'occult_knowledge', 'position'
            ]
        )
        || jsonb_strip_nulls(jsonb_build_object(
            'corruption', players.stats -> 'corruption',
            'current_dp', players.stats -> 'current_dp',
            'magic_points', players.stats -> 'magic_points',
            'death_room_id', players.stats -> 'death_room_id',
            'death_location', players.stats -> 'death_location',
            'fear', players.stats -> 'fear',
            'occult_knowledge', players.stats -> 'occult_knowledge',
            'position', players.stats -> 'position'
        )),
        -- A soft delete is one-way: a save of a copy loaded before the delete committed must not undo it.
        is_deleted = players.is_deleted OR EXCLUDED.is_deleted,
        deleted_at = CASE WHEN players.is_deleted THEN players.deleted_at ELSE EXCLUDED.deleted_at END;

    INSERT INTO player_inventories (player_id, inventory_json, equipped_json)
    VALUES (p_player_id, p_inventory_json, p_equipped_json)
    ON CONFLICT (player_id) DO NOTHING;
END;
$$;

-- update_player_inventory: the player registry's inventory write (ADR-029 step 4), and the only one once a player
-- exists. Sets only the carried and equipped stacks: both copies of the carried stacks (players.inventory and
-- player_inventories.inventory_json, as upsert_player inserts them) and equipped_json, so a write never touches stats
-- or any other column.
CREATE OR REPLACE PROCEDURE :schema_name.update_player_inventory(
    p_player_id UUID,
    p_inventory TEXT,
    p_inventory_json TEXT,
    p_equipped_json TEXT
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE players SET inventory = p_inventory WHERE player_id = p_player_id;

    INSERT INTO player_inventories (player_id, inventory_json, equipped_json)
    VALUES (p_player_id, p_inventory_json, p_equipped_json)
    ON CONFLICT (player_id) DO UPDATE SET
        inventory_json = EXCLUDED.inventory_json,
        equipped_json = EXCLUDED.equipped_json;
END;
$$;

-- update_player_row: the player registry's players-row write (ADR-029 step 4). It sets only what a unit changed
-- (step 6a): p_changes holds the changed columns (current_room_id, respawn_room_id, experience_points, level,
-- is_admin, last_active, tutorial_instance_id, player_flags) and p_stats_changes the changed stats keys, merged in. Other writers
-- still save players outside the registry, so a write must never put back the aggregate's copy of anything it did not
-- change. The registry only writes players it loaded, so this is an UPDATE, never an insert.
CREATE OR REPLACE PROCEDURE :schema_name.update_player_row(
    p_player_id UUID,
    p_changes JSONB,
    p_stats_changes JSONB
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE players SET
        current_room_id = CASE
            WHEN p_changes ? 'current_room_id' THEN p_changes ->> 'current_room_id' ELSE current_room_id
        END,
        respawn_room_id = CASE
            WHEN p_changes ? 'respawn_room_id' THEN p_changes ->> 'respawn_room_id' ELSE respawn_room_id
        END,
        experience_points = CASE
            WHEN p_changes ? 'experience_points' THEN (p_changes ->> 'experience_points')::INT
            ELSE experience_points
        END,
        level = CASE WHEN p_changes ? 'level' THEN (p_changes ->> 'level')::INT ELSE level END,
        is_admin = CASE WHEN p_changes ? 'is_admin' THEN (p_changes ->> 'is_admin')::INT ELSE is_admin END,
        last_active = CASE
            WHEN p_changes ? 'last_active' THEN (p_changes ->> 'last_active')::TIMESTAMPTZ ELSE last_active
        END,
        tutorial_instance_id = CASE
            WHEN p_changes ? 'tutorial_instance_id' THEN p_changes ->> 'tutorial_instance_id'
            ELSE tutorial_instance_id
        END,
        player_flags = CASE
            WHEN p_changes ? 'player_flags' THEN (p_changes ->> 'player_flags')::INT ELSE player_flags
        END,
        -- A changed key sent as JSON null was removed (the respawn clears the death room).
        stats = (stats || COALESCE(p_stats_changes, '{}'::JSONB)) - ARRAY(
            SELECT change.key FROM jsonb_each(COALESCE(p_stats_changes, '{}'::JSONB)) AS change
            WHERE change.value = 'null'::JSONB
        )
    WHERE player_id = p_player_id;
END;
$$;

-- get_user_id_by_username_ci: case-insensitive username -> user id lookup (#633). Backs both
-- the registration existence check and the login lookup in server/auth/endpoints.py -- callers
-- that need the mapped User ORM entity follow up with session.get(User, id) to keep identity-map
-- tracking, rather than hydrating User from this row directly.
CREATE OR REPLACE FUNCTION :schema_name.get_user_id_by_username_ci(p_username text) -- noqa: PRS
RETURNS UUID
LANGUAGE plpgsql
AS $$
DECLARE
    v_id uuid;
BEGIN
    SELECT id INTO v_id FROM users WHERE lower(username) = lower(p_username);
    RETURN v_id;
END;
$$;

-- reserve_invite / capture_invite: auth-and-capture pair for invite-only registration (#733),
-- mirroring a payment auth hold. Both calls MUST run in the same caller transaction/session:
--
--   reserve_invite  (AUTH)    - takes a row lock on the invite and reports whether it is
--                                currently claimable, without consuming it. The lock is held
--                                until the caller's transaction ends, so no other session can
--                                also reserve or capture the same code until then.
--   capture_invite  (CAPTURE) - finalizes a reservation: marks the invite inactive and records
--                                the consuming user. Safe to call only after a successful
--                                reserve_invite() in the same transaction.
--
-- If the caller's work between reserve and capture fails (e.g. duplicate username) and the
-- transaction rolls back, the row lock releases and the invite is left untouched - an implicit
-- void, the same way an unrouted auth hold expires. No separate void procedure is needed.
CREATE OR REPLACE FUNCTION :schema_name.reserve_invite(p_invite_code text) -- noqa: PRS
RETURNS BOOLEAN
LANGUAGE plpgsql
AS $$
DECLARE
    v_is_active boolean;
BEGIN
    SELECT is_active INTO v_is_active
    FROM invites
    WHERE invite_code = p_invite_code
    FOR UPDATE;

    RETURN COALESCE(v_is_active, false);
END;
$$;

CREATE OR REPLACE FUNCTION :schema_name.capture_invite(p_invite_code text, p_used_by_user_id UUID) -- noqa: PRS
RETURNS BOOLEAN
LANGUAGE plpgsql
AS $$
DECLARE
    v_updated integer;
BEGIN
    -- is_active = true here is defense-in-depth, not the primary guard - reserve_invite's row
    -- lock is what makes this race-free. It still protects a caller that (incorrectly) calls
    -- capture_invite() without a preceding reserve_invite() in the same transaction.
    UPDATE invites
    SET is_active = false, used_by_user_id = p_used_by_user_id
    WHERE invite_code = p_invite_code
      AND is_active = true;
    GET DIAGNOSTICS v_updated = ROW_COUNT;
    RETURN v_updated > 0;
END;
$$;
