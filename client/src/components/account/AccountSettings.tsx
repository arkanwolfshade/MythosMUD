import { useState } from 'react';
import {
  changePassword,
  deleteAccount,
  fetchRecoveryCodes,
  newPasswordProblem,
  regenerateRecoveryCodes,
} from '../../mythosApp/accountApi.js';
import { secureTokenStorage } from '../../utils/security.js';
import { AccountField } from './AccountField.js';
import { ACCOUNT_BUTTON_CLASS } from './accountStyles.js';
import { RecoveryCodesList } from './RecoveryCodesList.js';
import { useAccountAction } from './useAccountAction.js';

const token = (): string => secureTokenStorage.getToken() ?? '';

/** Shown once the server has revoked this session. */
function SignedOut({ message, onSignedOut }: { message: string; onSignedOut: () => void }) {
  return (
    <div className="space-y-2">
      <p role="status" className="text-mythos-terminal-text">
        {message}
      </p>
      <button type="button" className={ACCOUNT_BUTTON_CLASS} onClick={onSignedOut}>
        Return to login
      </button>
    </div>
  );
}

function ChangePasswordSection({ onChanged }: { onChanged: (message: string) => void }) {
  const [current, setCurrent] = useState('');
  const [next, setNext] = useState('');
  const [confirmation, setConfirmation] = useState('');
  const { busy, message, setMessage, run } = useAccountAction();

  const submit = () => {
    const problem = newPasswordProblem(next, confirmation);
    if (problem) {
      setMessage(problem);
      return;
    }
    void run(async () => {
      await changePassword(token(), current, next);
      onChanged('Password changed. Every session has been signed out.');
      return '';
    });
  };

  return (
    <section className="space-y-2">
      <h3 className="font-bold text-mythos-terminal-text">Change password</h3>
      <AccountField label="Current password" value={current} onChange={setCurrent} secret />
      <AccountField label="New password" value={next} onChange={setNext} secret />
      <AccountField label="Confirm new password" value={confirmation} onChange={setConfirmation} secret />
      <p role="status" className="text-mythos-terminal-text">
        {message}
      </p>
      <button type="button" className={ACCOUNT_BUTTON_CLASS} disabled={busy || !current} onClick={submit}>
        Change password
      </button>
    </section>
  );
}

function RecoveryCodesSection() {
  const [password, setPassword] = useState('');
  const [codes, setCodes] = useState<string[] | null>(null);
  const { busy, message, run } = useAccountAction();

  const load = (request: typeof fetchRecoveryCodes) => {
    void run(async () => {
      const loaded = await request(token(), password);
      setCodes(loaded);
      return loaded.length ? '' : 'You have no codes yet. Generate a set.';
    });
  };

  return (
    <section className="space-y-2">
      <h3 className="font-bold text-mythos-terminal-text">Recovery codes</h3>
      <AccountField label="Password to view codes" value={password} onChange={setPassword} secret />
      <p role="status" className="text-mythos-terminal-text">
        {message}
      </p>
      {codes?.length ? <RecoveryCodesList codes={codes} /> : null}
      <button
        type="button"
        className={ACCOUNT_BUTTON_CLASS}
        disabled={busy || !password}
        onClick={() => {
          load(fetchRecoveryCodes);
        }}
      >
        Show codes
      </button>
      <button
        type="button"
        className={ACCOUNT_BUTTON_CLASS}
        disabled={busy || !password}
        onClick={() => {
          load(regenerateRecoveryCodes);
        }}
      >
        Replace with new codes
      </button>
    </section>
  );
}

function DeleteAccountSection({ onDeleted }: { onDeleted: (message: string) => void }) {
  const [password, setPassword] = useState('');
  const [username, setUsername] = useState('');
  const { busy, message, run } = useAccountAction();

  return (
    <section className="space-y-2">
      <h3 className="font-bold text-mythos-terminal-error">Delete account</h3>
      <p className="text-mythos-terminal-text">Permanently removes the account and every character. No undo.</p>
      <AccountField label="Password to delete" value={password} onChange={setPassword} secret />
      <AccountField label="Type your username to confirm" value={username} onChange={setUsername} />
      <p role="status" className="text-mythos-terminal-text">
        {message}
      </p>
      <button
        type="button"
        className={ACCOUNT_BUTTON_CLASS}
        disabled={busy || !password || !username}
        onClick={() => {
          void run(async () => {
            await deleteAccount(token(), password, username);
            onDeleted('Account deleted.');
            return '';
          });
        }}
      >
        Delete my account
      </button>
    </section>
  );
}

interface AccountSettingsProps {
  /** The server has ended this session; the user can no longer play on it. */
  onSessionRevoked: () => void;
  onSignedOut: () => void;
}

/** Password, recovery codes and account deletion. Each action re-asks for the password. */
export function AccountSettings({ onSessionRevoked, onSignedOut }: AccountSettingsProps) {
  const [signedOutMessage, setSignedOutMessage] = useState('');
  const revoked = (message: string) => {
    setSignedOutMessage(message);
    onSessionRevoked();
  };

  if (signedOutMessage) {
    return <SignedOut message={signedOutMessage} onSignedOut={onSignedOut} />;
  }

  return (
    <div className="space-y-6">
      <ChangePasswordSection onChanged={revoked} />
      <RecoveryCodesSection />
      <DeleteAccountSection onDeleted={revoked} />
    </div>
  );
}
