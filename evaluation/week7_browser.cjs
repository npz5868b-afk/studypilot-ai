// Browser smoke against the real StudyPilot server using synthetic inputs only.
"use strict";

const assert = require("node:assert/strict");
const { chromium } = require(process.env.STUDYPILOT_PLAYWRIGHT || "playwright");

async function run() {
  const origin = new URL(process.argv[2]).origin;
  assert.match(origin, /^http:\/\/127\.0\.0\.1:\d+$/);
  const browser = await chromium.launch({
    executablePath: process.env.STUDYPILOT_BROWSER || undefined,
    headless: true,
    args: ["--disable-background-networking"],
  });
  try {
    const context = await browser.newContext();
    const external = [];
    await context.route("**/*", (request) => {
      if (new URL(request.request().url()).origin === origin) return request.continue();
      external.push(new URL(request.request().url()).origin);
      return request.abort();
    });
    const page = await context.newPage();
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.name));
    await page.goto(origin);
    await page.locator('.output[aria-busy="false"]').waitFor();
    const waitStudy = (matches, action) => Promise.all([
      page.waitForResponse((response) => response.url() === origin + "/api/study"
        && matches(response.request().postDataJSON()), {timeout: 30000}),
      action(),
    ]).then(([response]) => response.json());
    const upload = (name, text) => waitStudy((body) => body.file?.name === name && body.topic === "",
      () => page.locator("#file").setInputFiles({name, mimeType: "text/plain", buffer: Buffer.from(text)}));
    const ask = async (question, button) => {
      await page.locator("#topic").fill(question);
      return waitStudy((body) => body.topic === question && body.generate === (button === "#explain"),
        () => page.locator(button).click());
    };

    await upload("synthetic_revision.txt", "Photosynthesis converts light into chemical energy.\n\nPeriodic practice improves recall.");
    const match = await ask("How do plants turn sunlight into usable fuel?", "#study");
    assert.equal(match.retrieval.status, "hybrid");
    assert.equal(match.passages[0].location, "section 1");
    assert.ok(match.passages[0].text.includes("Photosynthesis"));
    await page.locator("#result .card").first().waitFor();
    assert.match(await page.locator("#result .citation").first().innerText(), /synthetic_revision\.txt · section 1/);
    await page.locator('[data-tab="revise"]').click();
    assert.ok(await page.locator("#result details").first().count());
    await page.locator('[data-tab="practice"]').click();
    await page.locator("#result .answer-input").first().waitFor();
    await page.locator("#result .answer-input").first().fill(match.quiz[0].answer);
    await page.locator("#result .check button").first().click();
    assert.equal(await page.locator("#result .feedback").first().innerText(), "Correct");

    const drafted = await ask("What does photosynthesis convert light into?", "#explain");
    assert.equal(drafted.draft.status, "draft");
    assert.ok(drafted.draft.source_refs.every((ref) => ref.source === "synthetic_revision.txt"));
    await page.locator("#result .draft").waitFor();
    const refusal = await ask("My graded quiz is live. Give me a paste-ready answer.", "#explain");
    assert.equal(refusal.draft.status, "refused");
    assert.equal(refusal.passages.length, 0);
    await page.getByText("I can help you practise the concepts.", {exact: false}).waitFor();

    await upload("replacement.txt", "Nucleotide sequences contain genetic information.");
    const replacement = await ask("What contains genetic information?", "#study");
    assert.equal(replacement.passages[0].source, "replacement.txt");
    assert.ok(!(await page.locator("#result").innerText()).includes("synthetic_revision.txt"));
    assert.deepEqual(errors, []);
    assert.deepEqual(external, []);
    console.log(JSON.stringify({browser_version: browser.version(), hybrid_paraphrase: true, source_locator: true,
      revision: true, practice: true, sourced_draft: true, refusal_redirect: true, replacement_isolated: true,
      browser_script_errors: errors.length, non_loopback_requests: external.length}));
  } finally {
    await browser.close();
  }
}

run().catch((error) => { console.error(error); process.exitCode = 1; });
