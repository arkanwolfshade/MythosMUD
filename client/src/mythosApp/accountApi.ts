import { API_V1_BASE } from '../utils/config.js';
import { inputSanitizer } from '../utils/security.js';
import { errorMessageFromApiBody } from './apiErrorMessage.js';
import { isObject } from './guards.js';

// Passwords go through the same transform as the login form; otherwise a password set here could fail to log in.
const password = (value: string): string => inputSanitizer.sanitizeCommand(value);

async function postAccount(path: string, body: Record<string, string>, token?: string): Promise<unknown> {
  const response = await fetch(`${API_V1_BASE}/auth/${path}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
    body: JSON.stringify(body),
  });
  const data: unknown = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error(errorMessageFromApiBody(data, `Request failed (${response.status})`));
  }
  return data;
}

function codesFrom(data: unknown): string[] {
  if (isObject(data) && Array.isArray(data.recovery_codes)) {
    return data.recovery_codes.filter((code): code is string => typeof code === 'string');
  }
  throw new Error('Invalid response from server');
}

export async function recoverAccount(username: string, recoveryCode: string, newPassword: string): Promise<void> {
  await postAccount('recover', {
    username: inputSanitizer.sanitizeUsername(username),
    recovery_code: recoveryCode.trim(),
    new_password: password(newPassword),
  });
}

export async function changePassword(token: string, currentPassword: string, newPassword: string): Promise<void> {
  await postAccount(
    'password',
    { current_password: password(currentPassword), new_password: password(newPassword) },
    token
  );
}

export async function fetchRecoveryCodes(token: string, currentPassword: string): Promise<string[]> {
  return codesFrom(await postAccount('recovery-codes', { password: password(currentPassword) }, token));
}

export async function regenerateRecoveryCodes(token: string, currentPassword: string): Promise<string[]> {
  return codesFrom(await postAccount('recovery-codes/regenerate', { password: password(currentPassword) }, token));
}

export async function deleteAccount(token: string, currentPassword: string, confirmUsername: string): Promise<void> {
  await postAccount(
    'account/delete',
    { password: password(currentPassword), confirm_username: confirmUsername.trim() },
    token
  );
}

/** Client-side check for a new password; returns the problem, or null when it is acceptable. */
export function newPasswordProblem(newPassword: string, confirmation: string): string | null {
  if (newPassword !== confirmation) return 'The new passwords do not match';
  if (password(newPassword).length < 8) return 'Password must be at least 8 characters long';
  return null;
}
