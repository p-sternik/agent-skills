// Optional browser integration test. Requires local lavish-axi, playwright-core and Chromium.
const assert = require('node:assert/strict');
const { execFile, execFileSync } = require('node:child_process');
const fs = require('node:fs');
const net = require('node:net');
const os = require('node:os');
const path = require('node:path');
const { promisify } = require('node:util');
const { chromium } = require('playwright-core');

async function test() {
  const socket = net.createServer();
  await new Promise(resolve => socket.listen(0, '127.0.0.1', resolve));
  const port = socket.address().port;
  await new Promise(resolve => socket.close(resolve));
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(), 'discovery-'));
  const env = {
    PATH: process.env.PATH, HOME: cwd, LAVISH_AXI_STATE_DIR: path.join(cwd, 'state'),
    LAVISH_AXI_HOST: '127.0.0.1', LAVISH_AXI_PORT: String(port), LAVISH_AXI_NO_OPEN: '1',
    LAVISH_AXI_TELEMETRY: '0', LAVISH_AXI_DISCOVER_ALL_INTERFACES: '0'
  };
  const file = path.join(cwd, 'workspace-review.html');
  const cli = (...args) => execFileSync('lavish-axi', args, { cwd, env, encoding: 'utf8', timeout: 20000 });
  const render = (checkpoint, revision, question, extra = {}) => {
    fs.writeFileSync(path.join(cwd, 'screen.json'), JSON.stringify({
      checkpoint, revision, title: checkpoint, hint: 'Synthetic fixture',
      stages: ['Projects', 'Review'], completed: revision === 'r1' ? 0 : 1,
      questions: question ? [question] : [], details: [{ title: 'Draft', body: '</script><img src=x>Example' }],
      ...extra
    }));
    execFileSync('python3', [path.resolve(__dirname, '../skills/workspace-discovery/scripts/render_review.py')], { cwd });
  };
  let browser, opened = false;
  try {
    render('Projects', 'r1', {
      id: 'projects', label: 'Repositories', kind: 'many', filter: true,
      options: [{ id: 'a', label: 'Alpha', reason: 'In scope' }, { id: 'b', label: 'Beta' }]
    });
    const info = cli(file);
    opened = true;
    const url = info.match(/http:\/\/127\.0\.0\.1:\d+\/session\/[\w-]+/)[0];
    assert.equal(new URL(url).port, String(port));
    browser = await chromium.launch({ executablePath: process.env.CHROMIUM });
    const page = await browser.newPage();
    page.setDefaultTimeout(10000);
    await page.goto(url);
    const frame = page.frameLocator('iframe').first();
    const send = async (reply = '') => {
      const args = ['poll', file, '--owner', 'discovery-test', '--timeout-ms', '15000'];
      if (reply) args.push('--agent-reply', reply);
      const poll = promisify(execFile)('lavish-axi', args, { cwd, env, timeout: 22000 });
      const click = async () => {
        await frame.getByText('Queue answers', { exact: true }).click();
        await page.getByRole('button', { name: 'Send to Agent', exact: true }).click();
      };
      const [{ stdout }] = await Promise.all([poll, click()]);
      return stdout.replaceAll('\\"', '"');
    };
    await frame.getByText('Select recommended').click();
    await frame.getByRole('searchbox').fill('Beta');
    assert.equal(await frame.getByText('Alpha').isVisible(), false);
    assert.equal(await frame.locator('img').count(), 0);
    const projects = await send();
    assert.ok(projects.includes('"projects":["a"]'), projects.slice(0, 500));
    render('Scanning', 'r2', null, {
      statusOnly: true, stages: ['Projects', 'Analysis', 'Review'],
      metrics: { processed: 3, total: 5, blocked: 1, used: 12, budget: 50, estimate: '8–14' }
    });
    await frame.getByText('12 / 50').waitFor();
    assert.equal(await frame.locator('form').count(), 0);
    assert.equal(await frame.getByRole('progressbar', { name: 'Processed' }).getAttribute('value'), '3');
    render('Conflicts', 'r3', {
      id: 'next', label: 'Next action', kind: 'one',
      options: [{ id: 'ask', label: 'Ask owner' }, { id: 'defer', label: 'Defer' }]
    }, { conflicts: [{
      title: 'Test deployment', priority: 'Blocking', impact: 'Trigger unknown',
      claims: [
        { source: 'CI', context: 'Current configuration', summary: 'Manual' },
        { source: 'Runbook', context: 'Older instructions', summary: 'Automatic' }
      ]
    }] });
    await frame.getByText('Trigger unknown').waitFor();
    assert.equal(await frame.locator('article .claims > div').count(), 2);
    await frame.getByText('Defer').click();
    assert.ok((await send('Review the conflicting sources.')).includes('"next":"defer"'));
    render('Review', 'r4', {
      id: 'decision', label: 'Review revision', kind: 'one',
      options: [{ id: 'approve', label: 'Approve' }, { id: 'cancel', label: 'Cancel' }]
    });
    await frame.getByText('Review revision').waitFor();
    assert.equal(await frame.locator(':checked').count(), 0);
    await frame.getByText('Approve', { exact: false }).first().click();
    const review = await send('Review the updated fixture.');
    assert.ok(review.includes('"revision":"r4"') && review.includes('"decision":"approve"'), review.slice(0, 500));
    cli('reply', file, '--agent-reply', 'Test complete.');
    console.log('PASS: selection, SDK, progress, conflicts, live reload, revision approval and final reply');
  } finally {
    if (opened) cli('stop');
    if (browser) await browser.close();
    fs.rmSync(cwd, { recursive: true, force: true });
  }
}

test().catch(error => { console.error(error); process.exitCode = 1; });
