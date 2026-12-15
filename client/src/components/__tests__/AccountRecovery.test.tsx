import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ThemeProvider } from '../../contexts/ThemeContext';
import { changePassword } from '../../mythosApp/accountApi';
import { MainMenuModal } from '../MainMenuModal';
import { AccountNoticeScreen } from '../account/AccountNoticeScreen';
import { RecoverAccountForm } from '../account/RecoverAccountForm';

const CODES = ['AAAA-BBBB-CCCC', 'DDDD-EEEE-FFFF'];

function okResponse(body: unknown): Response {
  return new Response(JSON.stringify(body), { status: 200, headers: { 'Content-Type': 'application/json' } });
}

function type(label: string, value: string): void {
  fireEvent.change(screen.getByLabelText(label), { target: { value } });
}

function click(name: string): void {
  fireEvent.click(screen.getByRole('button', { name }));
}

function openAccountView() {
  const onClose = vi.fn();
  const onLogoutClick = vi.fn();
  render(
    <ThemeProvider>
      <MainMenuModal isOpen onClose={onClose} onLogoutClick={onLogoutClick} />
    </ThemeProvider>
  );
  click('Settings');
  click('Account');
  return { onClose, onLogoutClick };
}

async function changePasswordInMenu(): Promise<void> {
  type('Current password', 'old-password');
  type('New password', 'long-enough-one');
  type('Confirm new password', 'long-enough-one');
  click('Change password');
  await screen.findByRole('button', { name: 'Return to login' });
}

describe('account view in the main menu', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it.each([
    ['the Return to login button', () => click('Return to login')],
    ['the close button', () => click('Close menu')],
    ['the backdrop', () => click('Dismiss menu (backdrop)')],
    ['Escape', () => fireEvent.keyDown(window, { key: 'Escape' })],
  ])('logs out after a password change when left by %s', async (_how, leave) => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(okResponse({ message: 'ok' }));
    const { onLogoutClick } = openAccountView();
    await changePasswordInMenu();

    leave();

    expect(onLogoutClick).toHaveBeenCalledOnce();
  });

  it('steps back with Escape without logging out when nothing changed', () => {
    const { onClose, onLogoutClick } = openAccountView();

    fireEvent.keyDown(window, { key: 'Escape' });

    expect(screen.getByRole('button', { name: 'Account' })).toBeInTheDocument();
    expect(onClose).not.toHaveBeenCalled();
    expect(onLogoutClick).not.toHaveBeenCalled();
  });

  it('does not submit mismatched passwords', () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch');
    openAccountView();
    type('Current password', 'old-password');
    type('New password', 'long-enough-one');
    type('Confirm new password', 'long-enough-two');

    click('Change password');

    expect(screen.getByText('The new passwords do not match')).toBeInTheDocument();
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it('shows codes, then replaces them', async () => {
    const fetchSpy = vi
      .spyOn(globalThis, 'fetch')
      .mockResolvedValueOnce(okResponse({ recovery_codes: CODES }))
      .mockResolvedValueOnce(okResponse({ recovery_codes: ['GGGG-HHHH-JJJJ'] }));
    openAccountView();
    type('Password to view codes', 'old-password');

    click('Show codes');
    expect(await screen.findByText('AAAA-BBBB-CCCC')).toBeInTheDocument();
    click('Replace with new codes');
    expect(await screen.findByText('GGGG-HHHH-JJJJ')).toBeInTheDocument();

    expect(screen.queryByText('AAAA-BBBB-CCCC')).not.toBeInTheDocument();
    expect(String(fetchSpy.mock.calls[1][0])).toContain('/v1/auth/recovery-codes/regenerate');
  });

  it('shows why the server refused', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ detail: 'Incorrect password' }), { status: 403 })
    );
    openAccountView();
    type('Password to view codes', 'wrong-password');

    click('Show codes');

    expect(await screen.findByText('Incorrect password')).toBeInTheDocument();
  });

  it('deletes the account with the typed username', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch').mockResolvedValue(okResponse({ message: 'ok' }));
    openAccountView();
    type('Password to delete', 'old-password');
    type('Type your username to confirm', 'keeper');

    click('Delete my account');

    expect(await screen.findByText('Account deleted.')).toBeInTheDocument();
    expect(JSON.parse(String(fetchSpy.mock.calls[0][1]?.body))).toEqual({
      password: 'old-password',
      confirm_username: 'keeper',
    });
  });

  it('copies the codes and offers them as a download', async () => {
    const writeText = vi.fn().mockResolvedValue(undefined);
    Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText } });
    URL.createObjectURL = vi.fn(() => 'blob:codes');
    URL.revokeObjectURL = vi.fn();
    const anchorClick = vi.spyOn(HTMLAnchorElement.prototype, 'click').mockImplementation(() => {});
    render(<AccountNoticeScreen codes={CODES} notice={null} onDone={vi.fn()} />);

    click('Copy');
    click('Download');

    expect(await screen.findByText('Copied')).toBeInTheDocument();
    expect(writeText).toHaveBeenCalledWith('AAAA-BBBB-CCCC\nDDDD-EEEE-FFFF');
    expect(anchorClick).toHaveBeenCalledOnce();
  });
});

describe('account recovery', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('blocks the codes screen until the user confirms they saved the codes', () => {
    const onDone = vi.fn();
    render(<AccountNoticeScreen codes={CODES} notice={null} onDone={onDone} />);

    expect(screen.getByText('AAAA-BBBB-CCCC')).toBeInTheDocument();
    const proceed = screen.getByRole('button', { name: 'Continue' });
    expect(proceed).toBeDisabled();
    fireEvent.click(screen.getByRole('checkbox', { name: 'I have saved these codes' }));
    fireEvent.click(proceed);

    expect(onDone).toHaveBeenCalledOnce();
  });

  it('shows a security notice with no checkbox', () => {
    render(<AccountNoticeScreen codes={[]} notice="Your password was changed." onDone={vi.fn()} />);

    expect(screen.getByText('Your password was changed.')).toBeInTheDocument();
    expect(screen.queryByRole('checkbox')).not.toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Continue' })).toBeEnabled();
  });

  it('does not submit a recovery when the new passwords differ', () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch');
    render(<RecoverAccountForm onBack={vi.fn()} />);
    type('Username', 'keeper');
    type('Recovery code', 'AAAA-BBBB-CCCC');
    type('New password', 'long-enough-one');
    type('Confirm new password', 'long-enough-two');
    fireEvent.click(screen.getByRole('button', { name: 'Reset password' }));

    expect(screen.getByText('The new passwords do not match')).toBeInTheDocument();
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it('submits a recovery and reports success', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch').mockResolvedValue(okResponse({ message: 'Password reset.' }));
    render(<RecoverAccountForm onBack={vi.fn()} />);
    type('Username', 'keeper');
    type('Recovery code', 'aaaa-bbbb-cccc');
    type('New password', 'long-enough-one');
    type('Confirm new password', 'long-enough-one');
    fireEvent.click(screen.getByRole('button', { name: 'Reset password' }));

    await waitFor(() =>
      expect(screen.getByText('Password reset. Sign in with your new password.')).toBeInTheDocument()
    );
    const [url, init] = fetchSpy.mock.calls[0];
    expect(String(url)).toContain('/v1/auth/recover');
    expect(JSON.parse(String(init?.body))).toEqual({
      username: 'keeper',
      recovery_code: 'aaaa-bbbb-cccc',
      new_password: 'long-enough-one',
    });
  });

  it('transforms passwords exactly as the login form does', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch').mockResolvedValue(okResponse({ message: 'ok' }));

    await changePassword('token', '  old-password  ', 'new-<b>password</b>');

    expect(JSON.parse(String(fetchSpy.mock.calls[0][1]?.body))).toEqual({
      current_password: 'old-password',
      new_password: 'new-password',
    });
  });
});
