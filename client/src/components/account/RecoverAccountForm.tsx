import { useState } from 'react';
import { newPasswordProblem, recoverAccount } from '../../mythosApp/accountApi.js';
import { AccountField } from './AccountField.js';
import { ACCOUNT_BUTTON_CLASS } from './accountStyles.js';
import { useAccountAction } from './useAccountAction.js';

/** Reset a forgotten password with a recovery code. */
export function RecoverAccountForm({ onBack }: { onBack: () => void }) {
  const [username, setUsername] = useState('');
  const [code, setCode] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmation, setConfirmation] = useState('');
  const { busy, message, setMessage, run } = useAccountAction();

  const submit = () => {
    const problem = newPasswordProblem(newPassword, confirmation);
    if (problem) {
      setMessage(problem);
      return;
    }
    void run(async () => {
      await recoverAccount(username, code, newPassword);
      return 'Password reset. Sign in with your new password.';
    });
  };

  return (
    <div className="login-container">
      <form
        className="login-form space-y-3"
        onSubmit={event => {
          event.preventDefault();
          submit();
        }}
      >
        <h1 className="login-title">Recover account</h1>
        <AccountField label="Username" value={username} onChange={setUsername} />
        <AccountField label="Recovery code" value={code} onChange={setCode} />
        <AccountField label="New password" value={newPassword} onChange={setNewPassword} secret />
        <AccountField label="Confirm new password" value={confirmation} onChange={setConfirmation} secret />
        <p role="status" className="text-mythos-terminal-text">
          {message}
        </p>
        <button type="submit" className={ACCOUNT_BUTTON_CLASS} disabled={busy}>
          Reset password
        </button>
        <button type="button" className={ACCOUNT_BUTTON_CLASS} onClick={onBack}>
          Back to login
        </button>
      </form>
    </div>
  );
}
