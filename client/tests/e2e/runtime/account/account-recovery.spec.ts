/**
 * A new account: register, save the recovery codes, lose the password, get back in with a code.
 */

import { expect, test, type Page } from '@playwright/test';

import { E2E_SERVER_URL } from '../../../../src/test/e2e-bootstrap';
import { LoginPage } from '../pages';

/** Seeded (and reset to unused) by scripts/seed_e2e_users.py. */
const INVITE_CODE = 'e2e-account-recovery';
const FIRST_PASSWORD = 'first-password';
const SECOND_PASSWORD = 'second-password';

async function submitRecovery(page: Page, username: string, code: string): Promise<void> {
  await page.getByRole('button', { name: 'Forgot password?' }).click();
  await page.getByLabel('Username').fill(username);
  await page.getByLabel('Recovery code').fill(code);
  await page.getByLabel('New password', { exact: true }).fill(SECOND_PASSWORD);
  await page.getByLabel('Confirm new password').fill(SECOND_PASSWORD);
  await page.getByRole('button', { name: 'Reset password' }).click();
}

async function deleteAccount(page: Page, username: string): Promise<void> {
  const login = await page.request.post(`${E2E_SERVER_URL}/v1/auth/login`, {
    data: { username, password: SECOND_PASSWORD },
  });
  const { access_token: token } = (await login.json()) as { access_token: string };
  const deleted = await page.request.post(`${E2E_SERVER_URL}/v1/auth/account/delete`, {
    headers: { Authorization: `Bearer ${token}` },
    data: { password: SECOND_PASSWORD, confirm_username: username },
  });
  expect(deleted.ok()).toBe(true);
}

test('registration shows recovery codes, and one of them resets a forgotten password', async ({ page }) => {
  const username = `rec${Date.now().toString(36)}`;
  const loginPage = new LoginPage(page);

  await loginPage.navigate();
  await page.getByRole('button', { name: 'Need an account? Register' }).click();
  await page.getByTestId('username-input').fill(username);
  await page.getByTestId('password-input').fill(FIRST_PASSWORD);
  await page.getByPlaceholder('Invite Code').fill(INVITE_CODE);
  await page.getByTestId('login-button').click();

  const codesScreen = page.getByRole('dialog', { name: 'Save your recovery codes' });
  await expect(codesScreen.getByRole('listitem')).toHaveCount(10);
  const code = await codesScreen.getByRole('listitem').first().innerText();
  await expect(codesScreen.getByRole('button', { name: 'Continue' })).toBeDisabled();
  await codesScreen.getByRole('checkbox', { name: 'I have saved these codes' }).check();
  await codesScreen.getByRole('button', { name: 'Continue' }).click();
  await expect(codesScreen).toBeHidden();

  // Forget the session, as on another machine.
  await page.evaluate(() => {
    localStorage.clear();
    sessionStorage.clear();
  });
  await loginPage.navigate();

  await submitRecovery(page, username, code);
  await expect(page.getByText('Password reset. Sign in with your new password.')).toBeVisible();
  await page.getByRole('button', { name: 'Back to login' }).click();

  // The code is spent.
  await submitRecovery(page, username, code);
  await expect(page.getByText('Invalid username or recovery code')).toBeVisible();
  await page.getByRole('button', { name: 'Back to login' }).click();

  await loginPage.login(username, SECOND_PASSWORD);
  const notice = page.getByRole('dialog', { name: 'Account security notice' });
  await expect(notice).toContainText('recovery code');
  await notice.getByRole('button', { name: 'Continue' }).click();
  await expect(notice).toBeHidden();

  await deleteAccount(page, username);
});
