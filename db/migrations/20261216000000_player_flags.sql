-- Per-character on/off settings as bits of players.player_flags (#992).
--
-- player_flag_types names each bit; its rows are content (data/db/migrations).
--
-- Idempotent: safe to replay.

-- migrate:up
ALTER TABLE players ADD COLUMN IF NOT EXISTS player_flags integer NOT NULL DEFAULT 0;

CREATE TABLE IF NOT EXISTS player_flag_types (
    bit_index smallint PRIMARY KEY CHECK (bit_index BETWEEN 0 AND 30),
    flag_key text NOT NULL UNIQUE,
    description text NOT NULL
);

-- migrate:down
DROP TABLE IF EXISTS player_flag_types;
ALTER TABLE players DROP COLUMN IF EXISTS player_flags;
