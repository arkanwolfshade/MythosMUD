import { useState } from 'react';
import { RecoveryCodesList } from './RecoveryCodesList.js';
import { ACCOUNT_BUTTON_CLASS } from './accountStyles.js';

interface AccountNoticeScreenProps {
  /** New recovery codes (after registration); empty when only a notice is shown. */
  codes: string[];
  notice: string | null;
  onDone: () => void;
}

/** Blocking screen shown before the game: the first recovery codes, or a security notice. */
export function AccountNoticeScreen({ codes, notice, onDone }: AccountNoticeScreenProps) {
  const [saved, setSaved] = useState(false);
  const hasCodes = codes.length > 0;

  return (
    <div className="login-container">
      <div className="login-form space-y-4" role="dialog" aria-modal="true" aria-labelledby="account-notice-title">
        <h2 id="account-notice-title" className="text-2xl font-bold text-mythos-terminal-text">
          {hasCodes ? 'Save your recovery codes' : 'Account security notice'}
        </h2>
        {notice ? <p className="text-mythos-terminal-text">{notice}</p> : null}
        {hasCodes ? (
          <>
            <p className="text-mythos-terminal-text">
              These codes are the only way back in if you forget your password. There is no email reset, and nobody can
              restore the account for you. Each code works once.
            </p>
            <RecoveryCodesList codes={codes} />
            <label className="flex gap-2 text-mythos-terminal-text">
              <input
                type="checkbox"
                checked={saved}
                onChange={event => {
                  setSaved(event.target.checked);
                }}
              />
              I have saved these codes
            </label>
          </>
        ) : null}
        <button type="button" className={ACCOUNT_BUTTON_CLASS} disabled={hasCodes && !saved} onClick={onDone}>
          Continue
        </button>
      </div>
    </div>
  );
}
