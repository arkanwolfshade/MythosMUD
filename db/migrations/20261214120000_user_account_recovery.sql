-- Account recovery codes and per-user session revocation (no PII).
--
-- users.auth_epoch is carried in every access token; bumping it on a password change or recovery
-- rejects all tokens issued before. users.security_notice is shown once at the next login.
-- user_recovery_codes holds each code encrypted (AES-256-GCM) so its owner can view it again.
--
-- Idempotent: safe to replay.

-- migrate:up
ALTER TABLE users ADD COLUMN IF NOT EXISTS auth_epoch integer NOT NULL DEFAULT 0;
ALTER TABLE users ADD COLUMN IF NOT EXISTS security_notice text;

CREATE TABLE IF NOT EXISTS user_recovery_codes (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id uuid NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    ciphertext text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_user_recovery_codes_user_id ON user_recovery_codes (user_id); -- noqa: PG01

-- migrate:down
DROP TABLE IF EXISTS user_recovery_codes;
ALTER TABLE users DROP COLUMN IF EXISTS security_notice;
ALTER TABLE users DROP COLUMN IF EXISTS auth_epoch;
