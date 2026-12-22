/**
 * Puts the chat in a mode, in a page that Playwright drives. The one place that
 * knows how, for every script that films the agent or asks it something.
 *
 *   await chooseMode(page, 'auto');                       // auto, plan, ask or tutor
 *   await chooseMode(page, 'tutor', { click: clickEl });  // on camera, with the script's own click
 *
 * Since 2026-12-22 the mode is a button of the message box that opens a menu
 * (components/ModeMenu.tsx). Before, it was three tabs in the header: Agent,
 * Basic, Tutor. velxio.dev has the tabs until that is deployed, and again after
 * a rollback, so a script says 'auto' to either one.
 *
 * It opens the panel when it is folded, and it throws when the chat did not end
 * in that mode. The scripts used to go on without a word when their tab was not
 * there, and a take of the wrong mode looks like a good one.
 *
 * There are two copies, scripts/lib/agentMode.mjs of velxio-prod and
 * scripts/agentMode.mjs of velxio_docs: change both.
 */

/** In the order of the menu: a row is found by its place, because its name is
 *  in the language of the page. Each with the tab that did the same. */
const TAB_OF = { auto: 'Agent', plan: null, ask: 'Basic', tutor: 'Tutor' };
const MODES = Object.keys(TAB_OF);

const PANEL = '.velxio-agent-panel';
const FOLDED = '.velxio-agent-strip';
const TABS = `${PANEL} .mode-pills button`;
const BUTTON = `${PANEL} button.vx-mode`;
const BUTTON_NAME = `${BUTTON} .vx-mode-name`;
const ROWS = `${PANEL} .vx-mode-menu .vx-mode-row`;

/** 'auto' of 'auto', 'Auto' and the tab's 'Agent'. */
export function modeOf(name) {
  const asked = String(name).toLowerCase();
  const mode = MODES.find((m) => m === asked || TAB_OF[m]?.toLowerCase() === asked);
  if (!mode) throw new Error(`no mode "${name}": ${MODES.join(', ')}`);
  return mode;
}

/** Returns what shows the mode, to point at: the button of the message box, or
 *  the tab. */
export async function chooseMode(page, name, { click = (el) => el.click(), timeout = 30_000 } = {}) {
  const mode = modeOf(name);
  await page.locator(`${PANEL}, ${FOLDED}`).first().waitFor({ state: 'visible', timeout });
  if (!(await page.locator(PANEL).isVisible())) await page.locator(FOLDED).first().click();
  await page.locator(`${BUTTON}, ${TABS}`).first().waitFor({ state: 'visible', timeout });

  if (await page.locator(TABS).count()) {
    if (!TAB_OF[mode]) throw new Error(`the chat of this page has the old tabs, and none is ${mode}`);
    const tab = page.locator(TABS).filter({ hasText: TAB_OF[mode] }).first();
    await click(tab);
    await settle(page, mode, async () => (await tab.getAttribute('aria-selected')) === 'true');
    return tab;
  }

  const button = page.locator(BUTTON);
  await click(button);
  const rows = page.locator(ROWS);
  await rows.first().waitFor({ state: 'visible', timeout: 5000 });
  const found = await rows.count();
  if (found !== MODES.length) throw new Error(`the menu has ${found} modes, and this script knows ${MODES.join(', ')}`);
  const row = rows.nth(MODES.indexOf(mode));
  // Its name alone: after it comes the plan that has the mode, or "Free".
  const said = await row.locator('strong').evaluate((el) => el.firstChild.textContent);
  await click(row);
  await settle(page, mode, async () =>
    !(await rows.count()) && (await page.locator(BUTTON_NAME).textContent()) === said);
  return button;
}

/** A mode the plan does not have opens the plans, and the chat stays as it was. */
async function settle(page, mode, isIn) {
  for (let i = 0; i < 25; i++) {
    if (await isIn()) return;
    await page.waitForTimeout(200);
  }
  throw new Error(`the chat did not go to ${mode}: does the plan of this account have it?`);
}
