import { fireEvent, render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';

import { secureTokenStorage } from '../../utils/security';
import { AppRootViews } from '../AppRootViews';
import { persistTokensAndApplySession, type AuthSessionSetters } from '../applyAuthenticatedSession';
import { MythosLoginForm, type MythosLoginFormProps } from '../MythosLoginForm';
import type { MythosAppViewModel } from '../mythosAppViewModel';

function setters(): AuthSessionSetters {
  return {
    setAuthToken: vi.fn(),
    setIsAuthenticated: vi.fn(),
    setCharacters: vi.fn(),
    setCreationStep: vi.fn(),
    setShowCharacterSelection: vi.fn(),
    setAccountNotice: vi.fn(),
  };
}

const session = { access_token: 'token', token_type: 'bearer', user_id: 'id', characters: [] };

describe('account notice after signing in', () => {
  beforeEach(() => {
    secureTokenStorage.clearAllTokens();
  });

  it('holds the new recovery codes from registration', () => {
    const applied = setters();

    persistTokensAndApplySession({ ...session, recovery_codes: ['AAAA-BBBB-CCCC'] }, 'keeper', applied);

    expect(applied.setAccountNotice).toHaveBeenCalledWith({ codes: ['AAAA-BBBB-CCCC'], notice: null });
  });

  it('holds a security notice from login', () => {
    const applied = setters();

    persistTokensAndApplySession({ ...session, security_notice: 'Password changed.' }, 'keeper', applied);

    expect(applied.setAccountNotice).toHaveBeenCalledWith({ codes: [], notice: 'Password changed.' });
  });

  it('clears any earlier notice on an ordinary login', () => {
    const applied = setters();

    persistTokensAndApplySession({ ...session, recovery_codes: [], security_notice: null }, 'keeper', applied);

    expect(applied.setAccountNotice).toHaveBeenCalledWith(null);
  });

  it('shows the notice ahead of the game, and dismisses it on Continue', () => {
    const setAccountNotice = vi.fn();
    const vm = {
      showDemo: false,
      isAuthenticated: true,
      accountNotice: { codes: [], notice: 'Password changed.' },
      setAccountNotice,
      showCharacterSelection: true,
      characters: [{}],
      creationStep: 'stats',
    } as unknown as MythosAppViewModel;
    render(<AppRootViews {...vm} />);

    expect(screen.getByRole('dialog', { name: 'Account security notice' })).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: 'Continue' }));

    expect(setAccountNotice).toHaveBeenCalledWith(null);
  });
});

describe('login form recovery link', () => {
  const props: MythosLoginFormProps = {
    usernameInputRef: { current: null },
    playerName: '',
    setPlayerName: vi.fn(),
    password: '',
    setPassword: vi.fn(),
    inviteCode: '',
    setInviteCode: vi.fn(),
    isRegistering: false,
    error: null,
    isSubmitting: false,
    handleKeyDown: vi.fn(),
    handleLoginClick: vi.fn(),
    handleRegisterClick: vi.fn(),
    toggleMode: vi.fn(),
    setShowDemo: vi.fn(),
  };

  it('opens the recovery form and comes back', () => {
    render(<MythosLoginForm {...props} />);

    fireEvent.click(screen.getByRole('button', { name: 'Forgot password?' }));
    expect(screen.getByLabelText('Recovery code')).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: 'Back to login' }));

    expect(screen.getByTestId('username-input')).toBeInTheDocument();
  });

  it('is not offered while registering', () => {
    render(<MythosLoginForm {...props} isRegistering />);

    expect(screen.queryByRole('button', { name: 'Forgot password?' })).not.toBeInTheDocument();
  });
});
