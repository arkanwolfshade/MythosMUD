import { useState } from 'react';
import { ACCOUNT_BUTTON_CLASS } from './accountStyles.js';

function downloadCodes(codes: string[]): void {
  const url = URL.createObjectURL(new Blob([`MythosMUD recovery codes\n\n${codes.join('\n')}\n`]));
  const link = document.createElement('a');
  link.href = url;
  link.download = 'mythosmud-recovery-codes.txt';
  link.click();
  URL.revokeObjectURL(url);
}

/** Recovery codes with Copy and Download. */
export function RecoveryCodesList({ codes }: { codes: string[] }) {
  const [status, setStatus] = useState('');

  const copyCodes = async () => {
    try {
      await navigator.clipboard.writeText(codes.join('\n'));
      setStatus('Copied');
    } catch {
      setStatus('Could not copy; select the codes or download them instead');
    }
  };

  return (
    <div className="space-y-2">
      <ul className="grid grid-cols-2 gap-1 font-mono text-mythos-terminal-primary select-all">
        {codes.map(code => (
          <li key={code}>{code}</li>
        ))}
      </ul>
      <div className="flex gap-2">
        <button type="button" className={ACCOUNT_BUTTON_CLASS} onClick={() => void copyCodes()}>
          Copy
        </button>
        <button
          type="button"
          className={ACCOUNT_BUTTON_CLASS}
          onClick={() => {
            downloadCodes(codes);
          }}
        >
          Download
        </button>
      </div>
      <p role="status" className="text-sm text-mythos-terminal-text-secondary">
        {status}
      </p>
    </div>
  );
}
