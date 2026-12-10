/**
 * Command sweep (ADR-029 step 9e-7): every registered command runs once through the real handler.
 *
 * Handlers catch broadly and answer the player with a friendly error, so a command that reads an attribute the
 * player no longer has (the switch to a plain `PlayerSnapshot`, step 9e-9) looks fine in the browser. The server's
 * logs do not: the failure is logged. This spec types one line per command, then reads what the server logged during
 * it and fails naming the command.
 *
 * - `errors.log`: any new line fails the command (the same rule the global teardown applies to the whole run).
 * - `warnings.log`: only a line naming `AttributeError` or `TypeError` fails, since warnings are otherwise routine.
 *
 * The lines live in `command-sweep-cases.json`; a unit test keeps it equal to the registered commands. The lines use
 * a player name and item names that do not exist, so a command reaches its handler (and loads the player) but
 * changes little that outlives the run. `ArkanWolfshade` is an administrator, so the admin commands run too.
 */
/// <reference types="node" />

import { expect, test, type Page } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { fileURLToPath } from 'url';

import { ensurePlayableConnection, executeCommand, getMessages, loginPlayer } from '../fixtures/auth';
import { TEST_TIMEOUTS } from '../fixtures/test-data';

const here = path.dirname(fileURLToPath(import.meta.url));
const logDir = path.resolve(here, '..', '..', '..', '..', '..', 'logs', 'e2e_test');

/** A server log flushes shortly after the handler returns; wait this long before reading what a command logged. */
const LOG_SETTLE_MS = 600;
const EXCEPTION_NAMES = /AttributeError|TypeError/;

interface SweepCase {
  command: string;
  line?: string;
  skip?: string;
}
type RunnableCase = SweepCase & { line: string };

const cases = JSON.parse(fs.readFileSync(path.join(here, 'command-sweep-cases.json'), 'utf-8')) as SweepCase[];
const runnable = cases.filter((sweepCase): sweepCase is RunnableCase => sweepCase.line !== undefined);

/** How far into each log the sweep has read. */
interface LogOffsets {
  errors: number;
  warnings: number;
}

/** What a log file holds past `offset`, and its new end. A file that does not exist yet is empty. */
function readFrom(file: string, offset: number): { text: string; end: number } {
  const full = path.join(logDir, file);
  const size = fs.existsSync(full) ? fs.statSync(full).size : 0;
  const buffer = Buffer.alloc(Math.max(0, size - offset));
  if (buffer.length === 0) return { text: '', end: size };
  const fd = fs.openSync(full, 'r');
  try {
    fs.readSync(fd, buffer, 0, buffer.length, offset);
  } finally {
    fs.closeSync(fd);
  }
  return { text: buffer.toString('utf-8'), end: size };
}

function endOf(file: string): number {
  return readFrom(file, Number.MAX_SAFE_INTEGER).end;
}

/** The log lines the last command added that count as a failure; moves `offsets` past them. */
function newFailures(offsets: LogOffsets): string[] {
  const errors = readFrom('errors.log', offsets.errors);
  const warnings = readFrom('warnings.log', offsets.warnings);
  offsets.errors = errors.end;
  offsets.warnings = warnings.end;
  return [errors.text.trim(), ...warnings.text.split('\n').filter(line => EXCEPTION_NAMES.test(line))].filter(
    text => text.length > 0
  );
}

function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/** The newest Game Info line as one short line of text, to show what a command did (a usage line means it never
 * reached the player). */
async function lastAnswer(page: Page): Promise<string> {
  const messages = await getMessages(page);
  const answer = (messages.at(-1) ?? '(nothing)').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ');
  return answer.trim().slice(0, 110);
}

test.describe('command sweep (ADR-029 9e-7)', () => {
  test('every registered command runs without a logged error', async ({ page }) => {
    test.setTimeout(15 * 60 * 1000);

    await loginPlayer(page, 'ArkanWolfshade', 'Cthulhu1');
    await page.getByTestId('command-input').waitFor({ state: 'visible', timeout: TEST_TIMEOUTS.GAME_LOAD });
    await ensurePlayableConnection(page, { username: 'ArkanWolfshade', password: 'Cthulhu1', timeoutMs: 45000 });

    const offsets: LogOffsets = { errors: endOf('errors.log'), warnings: endOf('warnings.log') };
    const failures: string[] = [];
    const answers: string[] = [];
    for (const sweepCase of runnable) {
      await executeCommand(page, sweepCase.line);
      await sleep(LOG_SETTLE_MS);
      const logged = newFailures(offsets);
      failures.push(...logged.map(text => `${sweepCase.line}\n    ${text.slice(0, 1500)}`));
      answers.push(`${sweepCase.line} -> ${await lastAnswer(page)}`);
    }

    console.log(`Command answers:\n${answers.join('\n')}`);
    expect(failures, `commands whose run was followed by a server error:\n${failures.join('\n')}`).toEqual([]);
  });
});
