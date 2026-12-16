import { render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { SkillAssignmentScreen } from '../SkillAssignmentScreen.tsx';

const skills = [{ id: 1, key: 'dodge', name: 'Dodge', base_value: 0, allow_at_creation: true }];

describe('SkillAssignmentScreen Dodge base (#992)', () => {
  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it('shows Dodge at half Dexterity, the value the player gets for free', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: true, json: () => Promise.resolve({ skills }) }));

    render(
      <SkillAssignmentScreen
        baseUrl="/api/v1"
        authToken="t"
        dexterity={65}
        onSkillsConfirmed={vi.fn()}
        onBack={vi.fn()}
        onError={vi.fn()}
      />
    );

    await waitFor(() => expect(screen.getByText(/Dodge is free at 32%/)).toBeInTheDocument());
    expect(screen.getAllByRole('option', { name: 'Dodge (base 32%)' }).length).toBeGreaterThan(0);
  });
});
