-- Account security: recovery codes, password changes, security notices, deletion.
-- Requires -v schema_name=<target_schema> (e.g. mythos_unit, mythos_dev).
-- Apply with: psql -d <db> -v schema_name=<schema> -f user_accounts.sql
--
-- Codes arrive already encrypted; the database never sees a plaintext code or password.
-- Bodies are plpgsql with unqualified names: table names resolve through the caller's search_path.

CREATE OR REPLACE FUNCTION :schema_name.get_recovery_codes(p_user_id uuid) -- noqa: PRS
RETURNS TABLE (id uuid, ciphertext text)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT c.id, c.ciphertext
    FROM user_recovery_codes c
    WHERE c.user_id = p_user_id
    ORDER BY c.created_at, c.id;
END;
$$;

CREATE OR REPLACE FUNCTION :schema_name.add_recovery_code(p_user_id uuid, p_ciphertext text) -- noqa: PRS
RETURNS void
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO user_recovery_codes (user_id, ciphertext)
    VALUES (p_user_id, p_ciphertext);
END;
$$;

-- False when the code was already used: of two concurrent redemptions only one deletes the row.
CREATE OR REPLACE FUNCTION :schema_name.delete_recovery_code(p_id uuid) -- noqa: PRS
RETURNS boolean
LANGUAGE plpgsql
AS $$
BEGIN
    DELETE FROM user_recovery_codes c WHERE c.id = p_id;
    RETURN FOUND;
END;
$$;

CREATE OR REPLACE FUNCTION :schema_name.delete_recovery_codes(p_user_id uuid) -- noqa: PRS
RETURNS void
LANGUAGE plpgsql
AS $$
BEGIN
    DELETE FROM user_recovery_codes c WHERE c.user_id = p_user_id;
END;
$$;

-- Bumping auth_epoch here revokes every token issued before the change.
CREATE OR REPLACE FUNCTION :schema_name.set_user_password( -- noqa: PRS
    p_user_id uuid, p_hashed_password text, p_notice text
)
RETURNS void
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE users u
    SET hashed_password = p_hashed_password,
        security_notice = p_notice,
        auth_epoch = u.auth_epoch + 1,
        updated_at = now()
    WHERE u.id = p_user_id;
END;
$$;

CREATE OR REPLACE FUNCTION :schema_name.get_user_auth_epoch(p_user_id uuid) -- noqa: PRS
RETURNS integer
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN (SELECT u.auth_epoch FROM users u WHERE u.id = p_user_id);
END;
$$;

-- Returns the pending notice and clears it, so it is shown once.
CREATE OR REPLACE FUNCTION :schema_name.take_security_notice(p_user_id uuid) -- noqa: PRS
RETURNS text
LANGUAGE plpgsql
AS $$
DECLARE
    v_notice text;
BEGIN
    SELECT u.security_notice INTO v_notice
    FROM users u
    WHERE u.id = p_user_id
    FOR UPDATE;
    UPDATE users u SET security_notice = NULL WHERE u.id = p_user_id;
    RETURN v_notice;
END;
$$;

-- Players, sanctions and recovery codes cascade; invite references are set to NULL.
CREATE OR REPLACE FUNCTION :schema_name.delete_user_account(p_user_id uuid) -- noqa: PRS
RETURNS void
LANGUAGE plpgsql
AS $$
BEGIN
    DELETE FROM users u WHERE u.id = p_user_id;
END;
$$;
