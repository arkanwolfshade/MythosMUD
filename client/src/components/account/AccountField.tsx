import { ACCOUNT_INPUT_CLASS } from './accountStyles.js';

interface AccountFieldProps {
  label: string;
  value: string;
  onChange: (value: string) => void;
  secret?: boolean;
}

export function AccountField({ label, value, onChange, secret = false }: AccountFieldProps) {
  return (
    <label className="block text-left text-mythos-terminal-text">
      {label}
      <input
        type={secret ? 'password' : 'text'}
        className={ACCOUNT_INPUT_CLASS}
        value={value}
        onChange={event => {
          onChange(event.target.value);
        }}
      />
    </label>
  );
}
