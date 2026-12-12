// Optional browser integration test. Requires local lavish-axi, playwright-core and Chromium.
const assert = require('node:assert/strict');
const { execFile, execFileSync } = require('node:child_process');
const fs = require('node:fs');
const net = require('node:net');
const os = require('node:os');
const path = require('node:path');
const { promisify } = require('node:util');
const { chromium } = require('playwright-core');
const patterns = require('../skills/workspace-discovery/assets/questions.json');

async function test() {
  const socket = net.createServer();
  await new Promise((resolve) => socket.listen(0, '127.0.0.1', resolve));
  const port = socket.address().port;
  await new Promise((resolve) => socket.close(resolve));
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(), 'discovery-'));
  const env = {
    PATH: process.env.PATH,
    HOME: cwd,
    LAVISH_AXI_STATE_DIR: path.join(cwd, 'state'),
    LAVISH_AXI_HOST: '127.0.0.1',
    LAVISH_AXI_PORT: String(port),
    LAVISH_AXI_NO_OPEN: '1',
    LAVISH_AXI_TELEMETRY: '0',
    LAVISH_AXI_DISCOVER_ALL_INTERFACES: '0',
  };
  const file = path.join(cwd, 'workspace-review.html');
  const scripts = path.resolve(__dirname, '../skills/workspace-discovery/scripts');
  const run = (script, ...args) =>
    JSON.parse(
      execFileSync('python3', ['-I', path.join(scripts, script), ...args], {
        cwd,
        encoding: 'utf8',
      }),
    );
  const cli = (...args) =>
    execFileSync('lavish-axi', args, { cwd, env, encoding: 'utf8', timeout: 20000 });
  const render = (checkpoint, revision, question, extra = {}) => {
    fs.writeFileSync(
      path.join(cwd, 'screen.json'),
      JSON.stringify({
        checkpoint,
        revision,
        title: checkpoint,
        hint: 'Synthetic fixture',
        stages: ['Projects', 'Review'],
        completed: revision === 'r1' ? 0 : 1,
        questions: question ? [question] : [],
        details: [{ title: 'Draft', body: '</script><img src=x>Example' }],
        ...extra,
      }),
    );
    execFileSync(
      'python3',
      [path.resolve(__dirname, '../skills/workspace-discovery/scripts/render_review.py')],
      { cwd },
    );
  };
  let browser,
    opened = false;
  try {
    const root = path.join(cwd, 'sources');
    for (const project of ['Alpha', 'Beta']) {
      const repo = path.join(root, project);
      fs.mkdirSync(path.join(repo, '.git'), { recursive: true });
      fs.writeFileSync(
        path.join(repo, '.git/config'),
        `[remote "origin"]\nurl = git@example.invalid:team/${project}.git\n`,
      );
      fs.writeFileSync(path.join(repo, 'pyproject.toml'), `[project]\nname = "${project}"\n`);
    }
    const labels = {
      standard: 'Standardowy',
      quick: 'Szybki',
      advanced: 'Zaawansowany',
      custom: 'Własny',
    };
    render(
      'Profil',
      'r0',
      {
        ...patterns.profile,
        label: 'Cel konfiguracji',
        options: patterns.profile.options.map(({ id }) => ({
          id,
          label: labels[id],
          reason: id === 'standard' ? 'Do codziennej pracy' : undefined,
        })),
      },
      {
        lang: 'pl',
        ui: {
          stage: 'Krok',
          recommended: 'Polecany',
          queue: 'Dodaj odpowiedź',
          send: 'Kliknij Send to Agent.',
          copy: 'Skopiuj odpowiedź.',
          changed: 'Dodaj zmienioną odpowiedź.',
        },
        stages: ['Profil', 'Projekty', 'Analiza', 'Weryfikacja'],
        completed: 0,
      },
    );
    const info = cli(file);
    opened = true;
    const url = info.match(/http:\/\/127\.0\.0\.1:\d+\/session\/[\w-]+/)[0];
    assert.equal(new URL(url).port, String(port));
    browser = await chromium.launch({ executablePath: process.env.CHROMIUM });
    const page = await browser.newPage();
    page.setDefaultTimeout(10000);
    await page.goto(url);
    const frame = page.frameLocator('iframe').first();
    const send = async (reply = '', queue = 'Queue answers') => {
      const args = ['poll', file, '--owner', 'discovery-test', '--timeout-ms', '15000'];
      if (reply) args.push('--agent-reply', reply);
      const poll = promisify(execFile)('lavish-axi', args, { cwd, env, timeout: 22000 });
      const click = async () => {
        await frame.getByText(queue, { exact: true }).click();
        await page.getByRole('button', { name: 'Send to Agent', exact: true }).click();
      };
      const [{ stdout }] = await Promise.all([poll, click()]);
      return stdout.replaceAll('\\"', '"');
    };
    await frame.getByText('Krok 1 / 4 · Profil').waitFor();
    assert.equal(await frame.locator(':checked').count(), 0);
    await frame.getByText('Polecany: Do codziennej pracy').click();
    assert.equal(await frame.getByText('standard', { exact: true }).count(), 0);
    const profile = await send('', 'Dodaj odpowiedź');
    assert.ok(profile.includes('"profile":"standard"'), profile.slice(0, 500));
    const scope = require('../skills/workspace-discovery/assets/scope.json');
    render(scope.checkpoint, scope.revision, null, {
      ...scope,
      hint: 'Test model, local browser, isolated scratch, no real data.',
      stages: ['Profile', 'Scope', 'Projects', 'Analysis', 'Review'],
      completed: 1,
    });
    await frame.getByText('Scope and data handling').waitFor();
    assert.equal(await frame.locator(':checked').count(), 0);
    await frame.getByText('Local repositories').click();
    await frame.getByText('Applications and repositories').click();
    await frame.getByText('Deployments', { exact: true }).click();
    assert.equal(await frame.locator('form').evaluate((form) => form.checkValidity()), false);
    await frame.getByText('Confirm the proposed terms').click();
    const consent = await send('Review scope and data handling.');
    for (const answer of [
      '"scope":"local"',
      '"areas":["apps","delivery"]',
      '"handling":"confirm"',
    ]) {
      assert.ok(consent.includes(answer), consent.slice(0, 500));
    }
    const inventory = run('scan.py', root);
    const plan = [
      { id: 'scope', label: 'Scope' },
      { id: 'selection', label: 'Projects', forAreas: ['apps'] },
      { id: 'delivery', label: 'Deployment', forAreas: ['delivery'] },
      { id: 'analysis', label: 'Analysis' },
      { id: 'review', label: 'Review' },
    ];
    const selection = {
      ...patterns.repositories,
      options: inventory.items.map((item) => ({
        id: item.path,
        label: item.path,
        evidence: item.remote,
        reason: item.path === 'Alpha' ? 'Matches the requested application' : undefined,
      })),
    };
    render('Projects', 'r1', selection, {
      plan,
      current: 'selection',
      areas: ['apps', 'delivery'],
      actions: ['back'],
    });
    await frame.getByText('Step 2 / 5 · Projects').waitFor();
    await frame.getByText('Select recommended').click();
    const back = await send('Select projects or revise the scope.', 'Back');
    assert.ok(
      back.includes('"action":"back"') && back.includes('"answers":{}'),
      back.slice(0, 500),
    );
    render(
      'Scope',
      'r1a',
      scope.questions.find((q) => q.id === 'areas'),
      {
        plan,
        current: 'scope',
        areas: ['apps', 'delivery'],
        metrics: { used: inventory.reads, budget: 50 },
      },
    );
    await frame.getByText('Step 1 / 5 · Scope').waitFor();
    await frame.getByText('Applications and repositories').click();
    const narrowed = await send('Choose the new scope.');
    assert.ok(narrowed.includes('"areas":["apps"]'), narrowed.slice(0, 500));
    render('Projects', 'r1b', selection, {
      plan,
      current: 'selection',
      areas: ['apps'],
      actions: ['back'],
      metrics: { used: inventory.reads, budget: 50 },
    });
    await frame.getByText('Step 2 / 4 · Projects').waitFor();
    await frame.getByText('5 / 50').waitFor();
    assert.equal(await frame.locator(':checked').count(), 0);
    assert.equal(await frame.getByText('Deployment', { exact: false }).count(), 0);
    await frame.getByText('Select recommended').click();
    await frame.getByRole('searchbox').fill('Beta');
    assert.equal(await frame.getByText('Alpha').isVisible(), false);
    assert.equal(await frame.locator('img').count(), 0);
    const projects = await send('Select projects.');
    assert.ok(projects.includes('"projects":["Alpha"]'), projects.slice(0, 500));
    const scan = run('scan.py', path.join(root, 'Alpha'), '--selected');
    assert.equal(scan.items[0].signal, 'Python');
    const draft = `# Application map\n\nAlpha: ${scan.items[0].signal} signal from ${scan.items[0].path}.\n`;
    const preview = [{ file: 'AGENTS.md', body: draft }];
    render('Scanning', 'r2', null, {
      statusOnly: true,
      plan,
      current: 'analysis',
      areas: ['apps'],
      preview,
      metrics: {
        processed: 1,
        total: 1,
        blocked: 0,
        used: inventory.reads + scan.reads,
        budget: 50,
      },
    });
    await frame.getByText('7 / 50').waitFor();
    assert.equal(await frame.locator('form').count(), 0);
    assert.equal(
      await frame.getByRole('progressbar', { name: 'Processed' }).getAttribute('value'),
      '1',
    );
    await frame.getByText('AGENTS.md').click();
    await frame.getByText('Alpha: Python signal', { exact: false }).waitFor();
    render('Ownership', 'r2b', {
      id: 'owner',
      label: 'Who owns Alpha?',
      kind: 'text',
      required: true,
      allowUnknown: true,
    });
    await frame.getByText("I don't know").click();
    assert.ok((await send('Confirm ownership if known.')).includes('"owner":null'));
    render(
      'Conflicts',
      'r3',
      {
        ...patterns.conflict,
        label: 'Next action',
        options: patterns.conflict.options.filter((option) => option.id !== 'verify'),
      },
      {
        conflicts: [
          {
            title: 'Alpha runtime',
            priority: 'Blocking',
            impact: 'Version unknown',
            claims: [
              { source: 'CI', context: 'Current configuration', summary: '3.12' },
              { source: 'Runbook', context: 'Older instructions', summary: '3.10' },
            ],
          },
        ],
      },
    );
    await frame.getByText('Version unknown').waitFor();
    assert.equal(await frame.locator('article .claims > div').count(), 2);
    await frame.getByText('Leave unresolved for now').click();
    assert.ok((await send('Review the conflicting sources.')).includes('"next":"defer"'));
    const target = path.join(cwd, 'workspace-knowledge');
    const staged = path.join(cwd, 'staged');
    fs.mkdirSync(staged);
    fs.writeFileSync(path.join(staged, 'AGENTS.md'), draft);
    assert.equal(run('validate_knowledge.py', staged, '--budget', '10').incomplete, false);
    render(
      'Review',
      'r4',
      { ...patterns.review, label: 'Review revision' },
      {
        plan,
        current: 'review',
        areas: ['apps'],
        hint: 'Create workspace-knowledge/AGENTS.md',
        details: [{ title: 'New file: AGENTS.md', body: draft }],
        readiness: [{ task: 'Determine runtime', status: 'Blocked', basis: 'Version unresolved' }],
      },
    );
    await frame.getByText('Review revision').waitFor();
    await frame.getByText('Version unresolved').waitFor();
    assert.equal(fs.existsSync(target), false);
    assert.equal(await frame.locator(':checked').count(), 0);
    await frame.getByText('Apply the reviewed files').click();
    const review = await send('Review the updated fixture.');
    assert.ok(
      review.includes('"revision":"r4"') && review.includes('"decision":"approve"'),
      review.slice(0, 500),
    );
    fs.renameSync(staged, target);
    assert.equal(fs.readFileSync(path.join(target, 'AGENTS.md'), 'utf8'), draft);
    assert.equal(run('validate_knowledge.py', target, '--budget', '10').pages, 1);
    cli('reply', file, '--agent-reply', 'Test complete.');
    console.log(
      'PASS: local onboarding, SDK, scanning, preview, unknown answer, readiness, approval and validated write',
    );
  } finally {
    if (opened) cli('stop');
    if (browser) await browser.close();
    fs.rmSync(cwd, { recursive: true, force: true });
  }
}

test().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
