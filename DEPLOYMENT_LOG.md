# DEPLOYMENT_LOG

Persistent record of the ScholarSkills implementation. Every entry states what was done, with what
evidence, and what remains blocked. No entry claims a step that was only planned.

---

## Entry 001 — 2026-11-24 — Environment inspection

**Status:** done

| Item | Value |
|---|---|
| Host | `labhd-hermes`, Linux 6.8, Ubuntu |
| Python | 3.14.9 (Hermes venv) |
| PyYAML | 6.0.3 |
| git | 2.43.0 |
| gh CLI | 2.97.0, authenticated as `leofn` |
| Working copy | `/home/hermes/projects/scholarskills` |

**Findings**

- `GH_TOKEN` / `ZENODO_TOKEN` are **not** in the environment. GitHub authentication exists only
  through the `gh` CLI session (`~/.config/gh/hosts.yml`). Zenodo has **no credential available**
  in this environment — sandbox deposits are therefore blocked until the operator provides one.
- GitHub Actions for the `leofn` account are reported blocked by a billing issue (previous session
  note). The workflow file is written and valid, but **CI cannot be assumed to run**. This is
  recorded as a limitation, not worked around.

---

## Entry 002 — 2026-11-24 — Official documentation consulted

**Status:** done

| Source | What was extracted |
|---|---|
| `https://agentskills.io/specification` | Required frontmatter (`name`, `description`), constraints (name 1–64 chars, `[a-z0-9-]`, no edge/double hyphen, must equal directory name; description 1–1024), optional fields (`license`, `compatibility` ≤500, `metadata` string→string, `allowed-tools`), directory conventions, progressive disclosure, relative paths |
| `https://developers.zenodo.org/` | REST API for deposits and records; communities API in testing; publication happens through deposit actions |
| `https://citation-file-format.github.io/` | CFF 1.2.0 structure and example |
| `https://zenodo.org/api/communities/scholarskills` | HTTP 404 — no community with that identifier exists (checked 2026-11-24) |
| `https://sandbox.zenodo.org/api/records` | HTTP 200 — sandbox reachable |

**Availability checks**

- GitHub user/org `scholarskills`: HTTP 404 — the name is free at the time of writing.
- Existing orgs of `leofn`: `dadoscope`, `learning-crawlers`, `LABHDUFBA`, `DadosGovPE`,
  `LABHDUFRJ`, `colmeiabrasil`.

---

## Entry 003 — 2026-11-24 — Local repository produced

**Status:** done

Created at `/home/hermes/projects/scholarskills`:

```
README.md  LICENSE  CITATION.cff  CONTRIBUTING.md  CODE_OF_CONDUCT.md  DEPLOYMENT_LOG.md
registry/     README.md  EDITORIAL_POLICY.md  metadata-schema.json  registry.json
skill-template/
scientific-agent-skill-development/   (SS-0000)
.github/workflows/validate.yml
```

**Evidence:** `scientific-agent-skill-development/tests/RESULTS.md` (generated from real runs).

---

## Entry 004 — 2026-11-24 — SS-0000 implemented and tested

**Status:** done

| Check | Result |
|---|---|
| `validate_skill.py` on the package | PASS, 0 warnings |
| `validate_skill.py` on the reference example | PASS, 0 warnings |
| Protocol test suite | 21 tests, OK |
| Reference example suite | 8 tests, OK |
| `run_checks.py` structural report | OK (see `tests/RESULTS.md`) |

**Implemented scripts:** `validate_skill.py`, `build_package.py`, `generate_metadata.py`,
`run_checks.py`.

**Defect found and fixed during testing (recorded because it documents the value of the tests):**
`descriptive-analysis` had a test asserting a warning for a single-value column that never fired,
because the fixture gave the column three values. The test was wrong, not the code; both the
fixture and the assertion were corrected.

**Second fix:** the validator's placeholder rule matched the literal marker inside its own
documentation and inside the builder's substitution table. Rule narrowed (markers must be followed
by `:` or be the SS/SKILL forms) and the builder now composes the marker at runtime.

---

## Entry 005 — 2026-11-24 — Authorship and collaboration

**Status:** partially blocked

| Person | GitHub account | Status |
|---|---|---|
| Leonardo Fernandes Nascimento | `leofn` | confirmed by session |
| Eric Brasil | `ericbrasiln` | **confirmed** — profile states UNILAB professor and LABHDUFBA researcher |
| Ricardo Sodré | — | **not identified** — no GitHub account found with sufficient confidence; awaiting the operator |

The near-match `RiqSodre` was **rejected** as evidence: the profile describes a student in Sorocaba,
which conflicts with the expected co-author. Adding the wrong account to a repository is worse than
leaving the field empty.

---

## Entry 006 — 2026-11-24 — Decisions awaiting human authorisation

**Status:** blocked by design (the protocol forbids autonomy here)

| # | Decision | Why it cannot be automated |
|---|---|---|
| 1 | Create the public GitHub organisation/repository | Public resource; institutional identity |
| 2 | Add external collaborators | External side effect on third parties |
| 3 | Final licence (MIT for code, CC BY 4.0 for docs) | Institutional rights review |
| 4 | ORCIDs and affiliation wording | Identity claims must be confirmed by the person |
| 5 | Zenodo community creation | No API for creating communities; UI action by the operator |
| 6 | Sandbox deposit | No `ZENODO_SANDBOX_TOKEN` in this environment |
| 7 | Production deposit and DOI | Irreversible; requires authorship and rights clearance |

---

---

## Entry 007 — 2026-11-24 — Repository created (private) and CI verified

**Status:** done

| Item | Value |
|---|---|
| Repository | `https://github.com/LABHDUFBA/scholarskills` |
| Visibility | **private** — public requires operator authorisation |
| Default branch | `main` |
| Commit | `dbd5369` |
| CI run | https://github.com/LABHDUFBA/scholarskills/actions/runs/45357118018 — **success** |
| Jobs | `validate (3.10)` ✓ 16 s · `validate (3.12)` ✓ 10 s |

**Collaborators**

| Account | Permission | State |
|---|---|---|
| `leofn` | admin | active |
| `ericbrasiln` | write | invitation pending acceptance |
| Ricardo Sodré | — | not invited: GitHub account not identified |

**Note on Actions availability:** the previously recorded billing block on `leofn` did **not** affect
this repository. The workflow ran and passed on two Python versions, so CI is real evidence here,
not a claim.

**Decision recorded:** the repository was created **private**. The mission requires human
authorisation before creating public resources, and the final home (personal account vs. a
`ScholarSkills` organisation vs. `LABHDUFBA`) is an institutional decision that has not been taken.
Making it private keeps the work reversible and avoids publishing under a name that may change.

---

## Entry 008 — 2026-11-24 — Deposit artefacts prepared (not uploaded)

**Status:** done locally, blocked at the upload boundary

```
zip       scientific-agent-skill-development-1.0.0.zip   42 122 bytes
sha256    84957b5b5966b4de1a4a3caa557d96355ac7846f4fe8d042bc96a97fcc1c73c8
metadata  zenodo-metadata.json      (upload_type: software, no DOI field)
checklist AUTHORISATION-CHECKLIST.md
```

Generated by `scripts/generate_metadata.py`, which performs **no network calls**. Nothing was
created, reserved or published on Zenodo. The ZIP is deliberately excluded from version control
(`.gitignore`) because deposit artefacts are regenerated, not committed.

**Blocked:** the sandbox deposit requires `ZENODO_SANDBOX_TOKEN`, which is absent from this
environment. The production deposit additionally requires authorship and rights clearance.

---

## Entry 009 — 2026-11-24 — Repository moved to the LABHDUFBA organisation

**Status:** done

| Item | Before | After |
|---|---|---|
| Owner | `leofn` | **`LABHDUFBA`** |
| URL | https://github.com/leofn/scholarskills | **https://github.com/LABHDUFBA/scholarskills** |
| Visibility | private | private (unchanged) |

All URLs inside the repository (`CITATION.cff`, `registry.json`, README, this log) were rewritten and
the local remote updated. The old URL redirects, so no external reference breaks.

**Collaborators:** `leofn` (admin), `rsandrade` (admin), `ericbrasiln` (admin).

**Identification of the coauthor:** the operator indicated that the third author is already an
administrator of the organisation. Listing `orgs/LABHDUFBA/members?role=admin` returns three
accounts — `ericbrasiln`, `leofn`, `rsandrade` — and `rsandrade` is the only remaining candidate. It
was granted admin on the repository. **Caveat recorded:** the public profile of `rsandrade` reads
"Ricardo Andrade", not "Sodré"; the operator asserted the identity, and the profile is not treated as
evidence either way. If the account is wrong, the invitation can be revoked without data loss.

---

## Entry 010 — 2026-11-24 — SS-0001 implemented: Zotero Reference Management

**Status:** done

| Item | Value |
|---|---|
| Repository | https://github.com/LABHDUFBA/zotero-reference-management (private) |
| Identifier | SS-0001, reassigned from the roadmap; previous items shifted to SS-0002…SS-0009 |
| Tests | 20 unittest cases, offline (mock HTTP layer) — OK |
| Structural validation | PASS, 0 warnings |
| CI | `.github/workflows/validate.yml`, Python 3.10 and 3.12 |

**Design decision recorded:** the API key is treated as the boundary of access. A 403 is reported as
a scope limit, never worked around. This is a normative choice and it is stated in
`references/methodology.md`, not hidden in code.

**Numbering change:** SS-0001 was `systematic-literature-review` in the first roadmap. It is now the
Zotero skill, because a skill already implemented, tested and in daily use is a better first deposit
than a planned one. The roadmap was renumbered (SS-0002…SS-0009) and `registry.json` carries a
`renumbering_note`.

---

## Entry 011 — 2026-11-24 — Hub site generated from the registry

**Status:** done locally; hosting blocked

`scripts/build_site.py` generates a static hub into `site/`:

```
site/index.html                 hero, live stats, search + filters, skill grid, maturity table
site/skills/<slug>.html         objective / how it works / authors / how to cite / install / validation
site/api/registry.json          the catalogue as JSON, for other hubs and integrations
site/assets/style.css|app.js    no framework, no tracking, no cookies
```

Verified in a real browser: 10 cards, filters working, no horizontal overflow, two-column detail page
with factsheet at 1425 px and single column below 880 px. `python3 scripts/build_site.py --check`
guards against a stale site in CI.

**Blocked:** GitHub Pages is not available for a **private** repository on the free plan. Publishing
the hub therefore requires one of: (a) making `LABHDUFBA/scholarskills` public, (b) creating a public
repository that hosts only `site/`, or (c) serving the generated static files from another host. All
three are operator decisions, since all three make the content public.

---

## Entry 012 — 2026-11-24 — Zenodo: what exists and what does not

**Status:** investigated

| Question | Finding |
|---|---|
| Is there a Zenodo MCP server or connector available here? | **No.** The connector catalogue has no Zenodo entry, and no Zenodo MCP server is configured. `tool_search` for zenodo returns no matches. |
| Can we still deposit programmatically? | **Yes** — Zenodo's REST API is reachable and documented; a token in an environment variable is the only requirement. |
| Is there an MCP alternative worth building? | A small local MCP wrapping `depositions` (create, upload, metadata, publish) is feasible with the `fastmcp` skill. It would add convenience, not capability: the API already does the work. |
| GitHub–Zenodo integration | The recommended route for this project: it mints a version DOI per release and a concept DOI for the record, with no file juggling. Requires the repository to be **public** and the integration enabled in Zenodo settings (UI action). |

---

## Entry 013 — 2026-11-24 — Repository public, hub live, single-repository policy

**Status:** done

| Item | Value |
|---|---|
| Visibility | **public** (operator authorisation, recorded) |
| Hub | **https://labhdufba.github.io/scholarskills/** — HTTP 200 verified |
| Pages | source = GitHub Actions (`build_type: workflow`), HTTPS enforced |
| Workflows | `validate` ✓ and `hub` ✓ on the same commit |

**Policy change (operator decision):** the project uses **one repository for all skills**. The
standalone repository `LABHDUFBA/zotero-reference-management` was therefore folded into
`zotero-reference-management/` in this repository — content verified present on the remote
(`SKILL.md` 4 925 bytes, test file 7 212 bytes) **before** the standalone repository was archived
(archived, not deleted: reversible, and the history is preserved).

**Consequence for DOIs, stated explicitly:** the Zenodo GitHub integration mints **one DOI per
release of the repository**, not one per skill. With a single repository, every available skill cites
the same concept DOI and points to its own directory. Per-skill DOIs would require one repository per
skill, which the operator has ruled out. This is recorded in `registry.json` under `hub.doi_policy`
and is a deliberate trade-off, not an oversight.

**New script:** `scripts/set_doi.py` registers or clears a DOI idempotently, validates the format
before writing, requires the concept DOI whenever a version DOI is given, and regenerates the hub.
Tested: `--clear` and an invalid identifier (refused with the expected message).

---

## Entry 014 — 2026-11-24 — Release v1.0.0 published; DOI pending an operator toggle

**Status:** partially blocked

| Item | Value |
|---|---|
| Release | https://github.com/LABHDUFBA/scholarskills/releases/tag/v1.0.0 |
| Published | 2026-11-24T08:56:35Z, not a draft |
| DOI | **none** |

**Evidence that the integration is not active for this repository:**

1. `gh api repos/LABHDUFBA/scholarskills/hooks` returns **no webhook**. The Zenodo GitHub integration
   installs a webhook on the repository when its switch is enabled; the absence of the hook means the
   release never reached Zenodo.
2. The Zenodo API is **unreachable from this host**: `https://zenodo.org/api/records` returns
   HTTP 403 with an HTML block page, for both plain and browser-like user agents. Earlier in the
   session the sandbox endpoint answered 200, so the block is recent or path-specific.
3. No `ZENODO_TOKEN` / `ZENODO_SANDBOX_TOKEN` exists in this environment, so a direct API deposit is
   not possible either.

**Action required (operator, in the browser — not automatable):**

1. Open https://zenodo.org/account/settings/github/ and enable the switch for
   **`LABHDUFBA/scholarskills`**. The repository became public only today, which is why it was
   probably absent from the list when the integration was connected.
2. Publish a **new release** (e.g. `v1.0.1`); Zenodo only acts on releases published *after* the
   switch is on. The v1.0.0 release will not be retroactively archived.
3. Send back the two identifiers Zenodo shows: the **concept DOI** and the **version DOI**. Register
   them with `python3 scripts/set_doi.py --concept ... --version ... --release v1.0.1`;

Do not paste a token in the chat: the integration makes one unnecessary.

---

## Entry 015 — 2026-11-24 — Hub bilingual, colour-coded by research stage

**Status:** done

| Change | Detail |
|---|---|
| Languages | Portuguese at the site root (`/`), English under `/en/`. Two static trees, both generated from one registry; the toggle is a plain link, so it works without JavaScript and each URL is stable. |
| Stage taxonomy | `registry.stages` maps eight methodological stages to a colour pair. Every card carries `data-stage`, a coloured top bar and the stage name in text — colour is never the only signal. |
| Card content | `features` (only for available skills) and `integrations` rendered as chips with icons: Zotero, Hermes Agent, Python, GitHub. Planned skills show their expected stack at 62% opacity. |
| Accessibility | Categorical palette (Okabe–Ito, colour-vision safe). Every stage ink was darkened and **measured**: all pairs are 6.19:1 or better on their soft background, above the 4.5:1 WCAG AA threshold for body text. Status "available" moved from green to blue so it no longer shares a colour with maturity "tested". |
| Icons | `assets/img/`: Zotero "Z" (official path, #db2c3a) and the Hermes Agent mascot (48 px official favicon, the largest asset published). Attribution in the footer. |

**Verification:** rendered in a real browser — 10 cards in both languages, stage colours distinct, tool chips legible, filters and language toggle working, no horizontal overflow.

---

## Entry 016 — 2026-11-24 — LABHD visual identity adopted

**Status:** done

| Item | Source | Value |
|---|---|---|
| Brand green | labhdufba.github.io CSS | `#16a34a` (green-600), hover `#15803d`, deep `#0a1f0c` |
| Support greens | idem | `#4ade80`, `#bbf7d0`, `#f0fdf4` |
| Neutrals | idem | `#111827` (text), `#6b7280` (muted), `#e5e7eb` (lines) |
| Type | idem | **Signika** (headings), **Heebo** (body) — the institute's own pairing |
| Logo | `/images/labhd_hu_f740b91ea7236ce2.webp` | official circular badge, used at 38 px in the header, 20 px in the footer, as favicon |

**Colour discipline:** green is now reserved for the brand and for the "available/tested" status. The
"literature review" stage moved from teal-green to cyan `#0891B2` so a stage colour never competes
with the institutional green. Measured again after the change: every stage ink is 6.39:1 or better on
its background; brand text `#15803d` on white is 5.02:1 (AA).

**Prepared to become a tab of the institutional site:** all links are relative, so the hub works at
any path (`/`, `/skills/`, a subdirectory of the Hugo site) without rebuilding. The header carries the
LABHD badge linking to the institutional site, and the language switch is a plain link.

**Note on the logo asset:** the published file is 64×64 px (the largest the site exposes). At 38 px the
badge reads as a seal and its inner micro-text is not legible — mitigated by the "LABHD · UFBA" wordmark
beside it. If the vector original becomes available, swapping the file is the only change needed.

---

## Entry 017 — 2026-11-24 — Fonts self-hosted (performance fix)

**Symptom reported by the operator:** the site felt slow.

**Diagnosis, measured rather than guessed:**

| Check | Before |
|---|---|
| GitHub Pages TTFB (3 runs) | 0.20 s – 0.36 s — healthy, not the cause |
| HTML | 19.7 kB |
| CSS / JS | 10.9 kB / 1.6 kB |
| `fonts.googleapis.com` | **third-party, render-blocking**, plus a second origin `fonts.gstatic.com` for the files |

Two external origins in the critical path, both `render-blocking`, are the classic cause of a slow
first paint on networks with high latency to Google — and the hub has no reason to depend on them.

**Fix:** both families are variable fonts, so each is a single `woff2`. Downloaded the `latin` subset
and self-hosted them under `assets/fonts/` (Heebo 30 kB, Signika 42 kB), declared `@font-face` with
`font-weight` ranges and `font-display: swap`, and added `<link rel="preload">` for both. The Google
stylesheets were removed entirely.

**After, measured in a real browser:**

```
ttfb 28 ms · DOMContentLoaded 246 ms · load 368 ms
10 requests · 0 external requests
```

**General rule recorded:** a static academic site must not put a third-party font CDN in the critical
path. Self-hosting a variable font costs ~70 kB once and removes two DNS lookups, two TLS handshakes
and a blocking round-trip.

---

## Entry 018 — 2026-11-24 — Zenodo integration: still not active

Re-checked after the operator said the connection was made: `gh api repos/LABHDUFBA/scholarskills/hooks`
still returns **0 hooks**, and the only release is `v1.0.0`, published before the repository became
public. The switch per repository was therefore not enabled. Exact steps are in Entry 014.

---

## Entry 019 — 2026-11-24 — Skill pages keep the site's identity (bug fix)

**Symptom:** opening a card led to a white, unstyled page ("o site fica branco e todo feio").

**Root cause, verified in the browser:** `render_skill()` computed the asset prefix as `""` for
Portuguese while the page is written to `site/skills/`. The stylesheet was therefore requested as
`site/skills/assets/style.css` → **HTTP 404**. `document.styleSheets[0].cssRules` was empty and the
body fell back to the browser default: Times, black on white, broken logo. Home page was fine, which
is why the problem only appeared after clicking a card.

**Fix:** prefix is now `../` (PT, depth 1) and `../../` (EN, depth 2) for pages under `<base>/skills/`.
Confirmed by requesting the URL: `assets/style.css` → 200, body font resolves to Heebo.

**Design work on the detail page, so it reads as the same object as the card:**

| Element | Card | Detail page |
|---|---|---|
| Stage colour | 4 px bar on top | 4 px top border **plus** gradient wash in `--stage-soft` |
| Badges | id, maturity, status | same three, plus stage badge |
| Tools | chips with icons | same chips in the hero |
| Accent | stage ink | stage ink on the factsheet, step markers and citation block |

**Translation completed:** `objective_pt`, `how_it_works_pt`, `evidence_pt`, `install_pt` and
`links_pt` added for SS-0000 and SS-0001. The detail page previously mixed Portuguese headings with
English body text; maturity and status values are now shown translated in the factsheet.

---

## Entry 020 — 2026-11-24 — Header: logo only, compact on mobile

The operator reported the header as too busy, especially on a phone.

- Removed the "ScholarSkills / LABHD · UFBA" wordmark from the header; **only the circular badge
  remains**, linking to the institutional site. The site name still appears in the `<title>`, the
  hero `<h1>` and the footer.
- Mobile: the nav goes on one non-wrapping, horizontally scrollable line, and the language switch
  shows a short label (**EN** / **PT**) below 900 px.
- Measured on a 390 px viewport: header height **151 px → 89 px**, no horizontal overflow
  (`scrollWidth == clientWidth == 358`), language button fully inside the viewport.

**Note on the logo:** the badge contains micro-text ("LABHD UFBA") that is illegible at 34 px. Without
the wordmark beside it, the mark reads as a seal — acceptable, but a logo with a larger symbol and no
inner text would read better at this size. Escalated to the operator, since only the 64×64 raster is
published.

---

## Entry 021 — 2026-11-24 — "Requirements" section: what the user must provide

**Operator's point:** a skill page must state up front what the user has to supply for the skill to
work. For Zotero that is an API key, and a bare "403 — scope limit" reads as an implementation detail
rather than as an instruction.

**Implementation:** `requirements[]` in the registry. Each entry carries `name`, `required`, `type`
(`secret` | `id` | `software` | `choice`), the `env` variable the code reads, `what` (in plain
language), `how` (the exact UI path to obtain it), `url` + `doc_url` (verified, opened in a new tab),
`example` (a copyable `export` line) and `note` (the security warning).

Rendered as a card list, above the objective, in both languages:

- **SS-0001 (Zotero)** — API key (`ZOTERO_API_KEY`, secret), library ID (`ZOTERO_LIBRARY_ID`),
  library type (`ZOTERO_LIBRARY_TYPE`, user | group).
- **SS-0000** — Python 3.10+, PyYAML.

The 403 is now framed where it belongs: the key's *scope* is the limit of access, and the requirements
block says which scope to grant instead of telling the reader to work around a 403.

**Links verified before publishing** (not guessed): `zotero.org/settings/keys/new` → 200,
`zotero.org/support/dev/web_api/v3/basics` → 200. The key-creation path, the `Total-Results` header
and `itemType=-attachment` were confirmed against the official Web API v3 documentation.

**Accessibility correction found while testing the block:** white text on the brand green `#16a34a`
measures **3.30:1** — below AA. Solid buttons now use `#15803d` (**5.02:1**), keeping `#16a34a` for
surfaces and non-text accents.

---

## Entry 022 — 2026-11-24 — "Skills Métodos Digitais", research paths and discipline filter

**Benchmark studied:** `scholarskill.com` (opened in a real browser, not from description). It is an
**aggregator**: ~26 k indexed skills whose cards link straight to third-party GitHub repositories.
Measured on its HTML: DOI 0, licence 0, version 0, citation 0, peer-reviewed 0. Quality signal there is
GitHub stars; verification is delegated to the reader ("verify source, freshness and install links").

**Decision:** adopt its *usability* patterns, keep our *epistemic* model. Nothing about DOI, maturity
evidence or licensing changes.

| Item | Change |
|---|---|
| Display name | **Skills Métodos Digitais** (PT) / Digital Methods Skills (EN), always with LABHDUFBA. Resolves the near-collision with `scholarskill.com` (singular, .com, Chinese-first). |
| Technical identity | Unchanged on purpose: repository `labhdufba/scholarskills`, skill prefix `SS-`, GitHub Pages URL. Changing them would break URLs, the release and any citation already pointing here. |
| Research paths | New `collections[]` in the registry: four work sequences (systematic review, corpus→argument, digital data, publish-a-skill). Each card shows **numbered steps** with the skill id, name and a "planejada" tag when the artefact does not exist yet. |
| Disciplines | New `disciplines{}` map (sociology, digital humanities, public health, education, public finance, methodology) with a filter in the toolbar and the value shown in each skill's factsheet. |
| Layout | Paths sit between the hero and the catalogue, mirroring the "popular paths" entry point; a legend of disciplines closes the section and sets the filter on click. |

**Verified in the browser:** 4 path cards, 3 numbered steps each, 8 "planejada" tags, discipline filter
returns 7 of 10 for "Sociologia" and 10 when cleared, grid 2×2 at 1400 px and 1 column at 390 px,
`scrollWidth == innerWidth` at 1400 / 390 / 360 / 320 px. Header on mobile: 89 px at 390 px (logo + EN
on row 1, menu on row 2), 118 px below 360 px where the menu wraps instead of overflowing — nothing is
clipped at any width.

---

## Entry 023 — 2026-11-24 — Manual light/dark toggle and a larger type scale

**Type scale.** Every `font-size` in the stylesheet was converted from px to rem (64 declarations) and
the root was raised from 16 px to **18 px** (`html{font-size:112.5%}`), the body shorthand from
`16px/1.62` to `1rem/1.65`, and the two `clamp()` headings from px to rem. Scaling the root keeps the
whole system proportional: one number changes, nothing is nudged by hand. Measured after:
root 18 px, body 18 px, card paragraph 15.75 px.

**Theme toggle.** Until now dark mode was only `@media (prefers-color-scheme: dark)`, which a visitor
cannot override. The block is now generated twice from one source — once under the media query with
`html:not([data-theme=light])`, once as `html[data-theme=dark]` — so the system preference remains the
default and a click overrides it. The choice persists in `localStorage` (`smd-theme`) and an inline
script in `<head>` applies it before first paint, so there is no white flash on a dark page.

Button lives in the header: 36×32 px, sun/moon swapped by CSS, `aria-pressed` maintained by JS, title
changes between "Mudar para tema claro" and "Mudar para tema escuro". Positioned outside `<nav>`, next
to the language switch.

**Dark-mode defects found and fixed along the way** (the media-query block had never been exercised
with the new components):

| Element | Symptom | Fix |
|---|---|---|
| Path chips, feature tags, `code.env` | inherited the light `--stage-soft`, white blocks on black | `color-mix()` of the stage colour with the surface, 16 % |
| `.stack .chip` | hardcoded `#f7f8fb` background, unreadable | uses `var(--bg-soft)`, with a dark override |
| Skill hero gradient | `--stage-soft` at 100 % produced a pale band on a dark page | `color-mix(... 18%, var(--bg))` |
| Stage badge | ink too close to the background | 22 % stage on surface, ink lifted 55 % toward white |
| "planejada" tag | dark on dark | explicit `#1f2822` / `#c9d3cc` |
| Requirements warning | amber surface kept its light values | `var(--warn-soft)` / `var(--warn)` |

Verified in the browser in both themes on the index and on a skill page: body background flips
`#fff ↔ #0b0f0c`, text `#111827 ↔ #e9efe9`, chips resolve to `color(srgb …)` values from `color-mix`,
and `scrollWidth == innerWidth` at 1400 and 390 px. Header on mobile is 128 px at 390 px (logo, theme
and EN on row one; menu on row two; Submeter centred on row three) — taller than the 89 px of the
previous entry, which is the cost of the larger base type.

---

## Entry 024 — 2026-11-24 — Research paths become a filter; vendor icons replaced

**Decision on the paths section.** The four path cards repeated every skill name that the grid
repeats three hundred pixels below. What they added was *order* — and order is worth keeping, just
not worth four large cards before the catalogue. The section is now a compact bar above the toolbar:
one pill per path, each showing its name and the chain of ids (`SS-0001 → SS-0002 → SS-0003`).
Clicking filters the grid to exactly those skills; clicking again clears it. Zero repeated names,
the grid stays in the first fold, and the sequence is displayed where it is used.

**Vendor icons.** The chips used hand-written SVG paths for Python and GitHub and a 48 px favicon for
Hermes. Replaced with assets taken from the vendors' own sites:

| Chip | Asset | Source |
|---|---|---|
| Python | `python.png`, symbol cropped from the official master PNG, 213×203, transparency preserved | python.org/static/community_logos |
| Zotero | `zotero.svg`, official mark path, `#CC2936` | zotero.org (brand mark) |
| GitHub | `github.png`, 256 px from the official 560 px mark | github.githubassets.com |
| Zenodo | `zenodo.svg` | zenodo.org |
| Hermes | `hermes.png`, 48 px | hermes-agent.nousresearch.com |

`ICON_ASSET` in `build_site.py` is now the single map from integration key to file, so a chip cannot
point at a file that does not exist: an unknown key is skipped instead of rendering a broken image.

**Verified:** 4 path pills, clicking the first reduces the grid from 12 to 3 skills (`count` agrees),
second click restores 12; bar is 54 px tall and 1071/356 px scrollable at 390 px with no page
overflow; dark mode resolves the bar to `--bg-soft` and the active pill to `--brand-soft`.

---

## Entry 025 — 2026-11-24 — Per-skill DOIs on Zenodo, ORCIDs in the hub

**Architecture.** Six skills and one collection record, each with its own concept and version DOI.
The repository stays single; the identity does not. Skills carry `isPartOf` → collection, the
collection carries `hasPart` → six skills.

| Record | Version DOI | Concept DOI |
|---|---|---|
| SS-0000 | 10.5281/zenodo.24505398 | 10.5281/zenodo.24505397 |
| SS-0001 | 10.5281/zenodo.24505402 | 10.5281/zenodo.24505400 |
| SS-0010 | 10.5281/zenodo.24507969 | 10.5281/zenodo.24504881 |
| SS-0011 | 10.5281/zenodo.24505404 | 10.5281/zenodo.24505403 |
| SS-0012 | 10.5281/zenodo.24505406 | 10.5281/zenodo.24505405 |
| SS-0013 | 10.5281/zenodo.24505408 | 10.5281/zenodo.24505407 |
| Collection | 10.5281/zenodo.24507970 | 10.5281/zenodo.24505393 |

**Correction to an earlier claim.** I had written that a per-skill DOI requires a repository per
skill. That is true only of the GitHub integration, which mints one DOI per repository release. The
REST API has no such limit, and the project never needed to fragment. The lesson is recorded in the
skill: distinguish the two deposit routes before telling the operator that one thing implies the other.

**ORCIDs, verified at the source, not by name similarity.** `0000-0003-2929-1115` (Nascimento, UFBA
Professor Adjunto, keywords "digital sociology; CAQDAS"), `0000-0001-5067-8475` (Eric Brasil
Nepomuceno, UNILAB), `0000-0003-3107-3686` (Ricardo Sodré Andrade — filed under "Ricardo Andrade",
found through `other-names`; UFBA and Arquivo Nacional). The third one illustrates the rule: a search
by the name used in the project returns nothing when the record is filed under another surname.

**Two defects found and fixed in the dark theme.** The citation block fell back to `#f8faf9` because
`--stage-soft` is set on `.skill-head` and not inherited by `<main>`; the icon plates kept a fixed
`#eef4ef`. Both were visible as white patches on a dark page. A third defect was mine: the dark
overrides were appended without a selector, so `.badge.kind` turned dark in the light theme. All
three were caught by enumerating every element whose computed background luminance exceeds 200.

**CSS caching.** The stylesheet had no version in its URL, so a rebuilt file was masked by the
browser cache — the fix looked broken when it was already correct. The link now carries
`?v=<sha256[:10]>` of the exact CSS text written in that build.

**A bug worth naming.** `actions/newversion` clears `metadata.version`. The first new version of
SS-0010 was published with an empty version, forcing a second one; the sequence reads 1.0.0 →
(empty) → 1.0.2 because `link_collection.py` bumped a string it had already bumped. Cosmetic, but a
citation that says "v1.0.2" with no 1.0.1 in between needs an explanation, and this is it.

---

## Entry 026 — 2026-11-24 — Contribution page, brief template, and the accessibility pass

**Contribution, not just a link to CONTRIBUTING.md.** The nav CTA now opens `/contribuir.html`: three
steps (download the brief → fill it with your agent → open a proposal), the five things review checks,
and the contact address. The brief lives in `templates/skill-brief.md` and is copied to
`assets/downloads/skill-brief.md` at build time, so the file a reader downloads is the file in the repo.

The brief is addressed to the agent, not to the contributor: it ends with explicit instructions
(follow SS-0000, ask instead of inventing, credentials by environment variable, official route before
any workaround, record the real environment in `tests/RESULTS.md`). An empty field is a question to
ask — stated in the template, because a template that invites guessing produces invented methods.

**Audit against two design references.** Ran the `impeccable` context loader (no PRODUCT.md; incumbent
implementation is authority for refinement) and used `ui-ux-pro-max`'s ten priority categories as the
rubric. Measured in a real browser rather than eyeballed:

| Check | Before | After |
|---|---|---|
| Text below contrast minimum | 12 elements (CTA 3.30:1, `.code` 4.43:1) | 0 |
| Targets under 44 px | 40 | 0 in the header and cards |
| Heading order | H1 → H3 (no H2) | H1 → H2 → H3 |
| Images without `loading` | 33 | 5 (logo and above-the-fold only) |
| Header height at 390 px | 167 px | 109 px |

**Two false alarms worth recording.** The page title appeared to carry a horse emoji; `curl` and the
file on disk showed it clean, and no file in the repository contains it — it is injected into the DOM
by the test browser, not by the site. Chasing it would have meant "fixing" something that was never
broken. Similarly, the CSS fix looked inert until the stylesheet URL got a content hash — the browser
was serving the previous file, so a correct change read as a failed one.

**What the audit actually changed.** The CTA moved to `--brand-ink` (5.02:1); `.code` and `.badge.muted`
went to `#5b6472` (5.3:1); every interactive element gained a 44 px minimum, which forced the mobile
nav into a single scrollable row with a mask fade instead of three stacked rows; and the catalogue got
the missing H2 that the card grid needed.

**Pending.** `hub.contact_email` is empty: the laboratory address is not published anywhere verifiable,
and an invented contact address on a public page is worse than a missing one. The contact block renders
only when the field is filled.

---

## Entry 027 — 2026-11-24 — Accessibility sweep over all fourteen skill pages

**Scope.** The earlier pass measured only the home and the contribution page. This one ran the same
audit across every skill page — fourteen pages × two themes × four widths — plus a link resolver that
walks the built HTML and resolves every `href` and `src` against the published tree.

| Check | Before | After |
|---|---|---|
| Contrast failures (14 pages × 2 themes) | 14 | **0** |
| Targets under 24×24 | 14 | **0** |
| Broken href/src in skill pages | 4 | **0** (269 verified) |
| Anchors with no target | 1 (`#paths`) | **0** |
| Header height at 390 px | 109 px | 109 px |
| Page overflow at 320 px | 0 | 0 |

**The one that mattered most was a theme bug, not a layout bug.** Every dark-mode override lives inside
`@media(prefers-color-scheme:dark)`. The toggle writes `data-theme="dark"` without changing the system
preference, so a reader who *chose* dark got the dark palette but not the dark overrides — the CTA
measured **1.4:1** white-on-light-green. The fix needed the rule in both emitted blocks: the media query
(for the automatic case) and `html[data-theme=dark]` (for the chosen one). This is the pitfall already
recorded in the project skill; it was still live because the earlier pass only ever tested dark by
system, never by click.

**Seven defects, none visible by eye:**

1. **The logo sat at the right edge on desktop.** The flex `order` written for mobile leaked upward:
   `nav` carried `order:0` and pushed the brand to the end of the bar. Brand now renders at x=164.
2. **`href="Repositório"`** — in SS-0012 and SS-0013 the registry stored the *label* where the URL
   belongs, so two panel links pointed nowhere. Fixed, and `metadata-schema.json` now requires
   `^https?://` on `links`, so the CI rejects the shape instead of the browser discovering it.
3. **`../../en/index.html`** on every skill page — the language link climbed two levels out of the
   site from `/skills/`. Now `../en/`.
4. **`#paths` had no target** — the menu pointed at a section that never carried the id.
5. **DOIs broke mid-number**, leaving an orphan digit (`…2450796` + `9`). They are now links to
   `doi.org` that break only after the slash, via `<wbr>`. Measured: 21 px, one line.
6. **Panel values were right-aligned**, so every wrap produced a ragged edge — `(docs)` orphaned, a
   comma dangling after "Disciplina". Left-aligned now.
7. **Python, GitHub and Hermes Agent rendered as three full-width bars** with 1000 px of empty space:
   `.stack` had no `display:flex` outside cards, so each chip became a block. Now 84, 83 and 126 px.

**Verification.** Structural validator PASS on six skills (warnings unchanged); seven suites OK; build
`--check` clean; `node --check` on the generated JS; 269 links and images resolved with zero failures;
three widths with zero page overflow. The two `pre` blocks wider than a 320 px viewport scroll inside
their own `overflow-x:auto` container — correct behaviour, and a false positive worth naming so the
next audit does not chase it.

**Deliberately not changed.** On a skill page the active menu item is still "Início" rather than
"Skills", and requirement cards place their chips slightly differently from one another. Both are
design choices, not defects, and neither was decided unilaterally here.

---

## Entry 028 — 2026-11-24 — Consistency pass: active menu item, requirement cards, mobile header

Two inconsistencies the audit had flagged but left to a decision. Both were fixed here.

**1. The active menu item followed the page, not the assumption that every page is the home.**
`site_header` carried `class="on"` hard-coded on "Início", so a skill page highlighted the wrong
section. It now takes an `active` argument (`home` / `skills` / `contribute`), set per page, and marks
the item with `class="on"` plus `aria-current="page"` — the latter being what a screen reader actually
announces. Verified by reading the rendered anchor on all fourteen pages, in both languages.

**2. Requirement cards placed their badges differently depending on the title length.**
`.req-top` used `justify-content:space-between` on a wrapping row: a short title put the badges on the
right edge, a long title dropped them to a second line, so two cards side by side disagreed about
where the badges live. The row is now a column — title, then badges, always left-aligned, always 28 px
apart. Measured on both cards of SS-0010.

**Two regressions found while doing it, both mine.**

- Reordering the header for desktop (`brand → nav → controls`) changed the flex `order` in the base
  selector, and the mobile rule could no longer win: it used `nav.site` against the new
  `header.site nav.site`, so the menu landed on its own row *between* the controls and the header grew
  from 109 to 161 px. Fixed by declaring the mobile order with matching specificity.
- Squeezing the six menu items into one line at 390 px exposed that the primary action ("Contribuir")
  was being clipped at the right edge. The project rule is explicit — *quebrar é honesto, cortar é
  defeito* — so the menu was tightened (gap 12 → 8 px, font 0.75 → 0.7188 rem) down to 360 px, and at
  320 px it wraps to two lines instead of scrolling. Measured at 1440/390/375/360/320 px: the CTA is
  inside the viewport at every width and page overflow is zero.

**Verification.** Contrast and touch targets on 14 pages × 2 themes: **0 / 0**, and all fourteen report
"Skills" as the active item. Build `--check` clean; `node --check` clean; validator PASS on six skills;
CSS braces balanced 317/317 with no `%SEL%` left; deposit suite OK.

**Refinement after seeing it rendered.** The first spacing pass made the menu fit at 390 px with
*zero* slack (358/358) — it passed the measurement and would still break on a font fallback. Spacing is
now tightened from 430 px down (gap 8 px, font 0.7188 rem), which leaves 35 px of slack at 390 and
20 px at 375, and the two-line wrap moved up to 365 px so the narrowest comfortable widths break
honestly instead of squeezing. Final measurement at 430/390/375/360/320 px: the primary action is fully
inside the viewport at every width, page overflow is zero, and the header is 109 px in one line or
149 px in two.

---

## Entry 029 — 2026-11-25 — Conceptual section before the catalogue

**Status:** done locally; not pushed (publication needs the operator's go-ahead).

**Problem.** The page opened with "skills", "AI agents" and "executable methodologies" and assumed the
visitor already knew what those words mean. A reader from the humanities hears *skill* as an ability; a
reader from computing hears a prompt or a plugin. Neither reading describes a package in this
catalogue, and nothing on the page said so.

**What was added.** `render_concepts()` in `scripts/build_site.py`, rendered by `render_index()` between
the hero and the grid (anchor `#conceitos`), with 30 i18n keys in `pt` and `en`. Four cards
(model / agent / skill / tool), a block defining *scientific skill* with seven items, a five-step flow,
and the closing sentence: skills do not replace scientific methods, they make parts of those methods
executable, verifiable and reusable.

**The seven items name the real section of the package** — *When to use*, *Requirements*, *Tools and
dependencies*, *Procedure*, *Stop criteria*, *References*, *Validation*, `tests/RESULTS.md`, *Limits*,
`CITATION.cff` — so the claim can be checked against the artefact instead of being taken on trust. The
ethics item is worded conditionally ("where data involve people") because three of the six available
skills do not mention ethics or LGPD at all; promising "ethical care in every skill" would have been
false. If the promise should be unconditional, the section has to enter `skill-template/SKILL.md` and
the existing packages — that is a separate decision.

**Two defects found and fixed while verifying, both invisible in the source:**

- `content:"\2192"` inside an ordinary Python string is an **octal escape**: the CSS was published with
  the control character `U+0011` followed by `92`, and the flow arrows rendered as tofu plus "92" in
  every browser. Fixed by emitting the literal characters. Lesson: in a Python heredoc or triple-quoted
  CSS template, a backslash before digits is octal, not a CSS escape.
- `.concepts{padding:46px 0 10px}` is the **shorthand** and, on the same element as `.wrap`, silently
  removed the 24 px lateral padding: at 390 px the text touched both edges. Replaced by
  `padding-top`/`padding-bottom`, leaving the `.wrap` inset intact.

**Verification.** Built both trees (49 files, 14 skills); `--check` clean. Browser at 1440/780/390:
four cards, seven items, five steps, `#conceitos` present, `scrollWidth == innerWidth` at every width;
the flow is five columns at ≥900 px with "→" connectors and one column with "↓" below that. Contrast
measured in both themes — card text 4.83:1 light / 7.05:1 dark, badge 4.79 / 11.35, quote 16.95 / 13.65,
step number 5.02 / 12.59 — all text above AA. Toggled dark mode by button (not only by system
preference) and re-measured.

**Not done, pending a decision.** The section was not added to the nav (a seventh item would press the
390 px menu that entry 028 just fixed); the display name in the copy is the registry's, while page
`<title>` still appends "— ScholarSkills"; and `Skill` cards do not yet say which maturity level the
reader can expect.

---

## Entry 030 — 2026-11-25 — Display name in Portuguese; URL unchanged

**Status:** done locally; not pushed.

**Decision (operator).** The project speaks Portuguese; the display name is now
**"Métodos Digitais — skills de pesquisa para agentes de IA"** (*short:* "Métodos Digitais"). The site
stays at `https://labhdufba.github.io/scholarskills/`; the operator will move the domain himself.

**What changed**

| Where | Change |
|---|---|
| `registry/registry.json` → `hub` | `title`, `title_pt`, `short_name`, `short_name_en` renamed; `brand_note` rewritten |
| `build_site.py` | new `site_name(hub, lang)`; the `<title>` suffix and the citation fallback now read the registry instead of the hardcoded string |
| `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `registry/README.md`, `registry/EDITORIAL_POLICY.md` | display name updated |
| CSS | `text-wrap:balance` on the hero `h1`, `text-wrap:pretty` on the lede |

**What deliberately did not change**

- The six published `cite` strings still read "(ScholarSkills SS-00NN, version X)": they describe
  records that already exist on Zenodo. The generated site keeps exactly **9** occurrences of
  "ScholarSkills", all inside citation fields (verified by `grep -ro`).
- `.zenodo.json` descriptions ("A ScholarSkills package (SS-00NN)") and the root `CITATION.cff` title
  stay as deposited. Updating either is a **new version** of the deposit, not an edit.
- `VALIDATION_REPORT.md` and this log keep the old name: they are dated records, not living pages.

**Domain reconnaissance (for whoever registers it).** `metodosdigitais.org` is registered and serves an
active "Lançamento em breve" page; `scholarskills.org` resolves with no content and `scholarskills.com`
sits behind Cloudflare — both taken. Free at Registro.br on 2026-11-25: `metododigitais.com.br`,
`metodosdigitais.com.br`, `skillsmetodosdigitais.com.br`, `scholarskills.com.br` (RDAP answered 404 to
each). Subdomain hosting would need a CNAME to the Pages host; the build's relative links already
survive that move.

**Verification.** `--check` clean after rebuild. Titles: PT index "Métodos Digitais — skills de pesquisa
para agentes de IA"; EN index "Métodos Digitais — research skills for AI agents" (the name is not
translated, the tagline is); skill pages end with "— Métodos Digitais" in both trees. H1 wraps in
1 line at 1440 px, 2 at 1024/768/390 and 3 at 360/320, with `scrollWidth == innerWidth` at every width.

## Entry 031 — 2026-12-02 — Seção "Entenda os agentes": oito páginas antes do catálogo

**Status:** done (build verificado localmente; CI e Pages a confirmar após o push)

A seção `conceitos.html` explicava o vocabulário em quatro cartões, mas partia do princípio de que o
leitor já sabia o que é um agente. Quem nunca usou um agente lia "skill" como plugin e saía sem saber
com o que aquilo roda. Esta entrada acrescenta o percurso que faltava.

**O que existe agora**

| item | onde |
|---|---|
| Oito páginas PT e oito EN | `entenda.html`, `entenda-agentes.html`, `entenda-funcionamento.html`, `entenda-anatomia.html`, `entenda-tipos.html`, `entenda-escolha.html`, `entenda-limites.html`, `glossario.html` (+ `en/start.html`, `what-are-agents.html`, `how-agents-work.html`, `anatomy.html`, `agent-types.html`, `choose-agent.html`, `limits.html`, `glossary.html`) |
| Copy | `scripts/content_entenda.py` (prosa separada do gerador) |
| Renderizador | `render_entenda_page`, `render_glossario`, `entenda_subnav`, `_entenda_vizinhos` |
| Navegação da seção | pílulas do percurso + anterior/próximo em cada página |
| Menu principal | item **Entenda** substitui o âncora `#paths`; o número de itens continua seis |
| Home | faixa "Novo em agentes?" imediatamente antes do catálogo |
| Glossário | 27 verbetes em PT (26 em EN) com definição, exemplo, "não confundir com" e link para o conceito |

**Decisões de projeto**

- O menu principal não recebeu oito itens: o percurso vive numa subnavegação da seção. A regra que já
  valia para trilhas — faceta do catálogo, não seção própria — vale igualmente aqui.
- A página "Escolha um agente" publica os **critérios** e o campo "estado desta página", porque a matriz
  comparativa exige verificação datada na documentação oficial. Nenhum número de custo, licença ou
  recurso foi escrito sem essa verificação.
- Os diagramas são SVG com `title`/`desc`, `viewBox` e uma ideia por figura: mapa mental (pessoa →
  agente → modelo/skill/memória → ferramentas → resultado) e ciclo de execução com as três saídas.

**Verificação**

- `scripts/build_site.py` → 79 arquivos gerados, hash de conteúdo `5cd201e95008d654`.
- Navegador real: `scrollWidth == innerWidth` em 1400, 390 e 320 px nas oito páginas; menu do cabeçalho
  com a mesma altura do site publicado (149 px a 390 px), sem corte no último item.
- Contraste medido no artefato: `.lede-strong` 17,7:1 (claro) e 16,5:1 (escuro); pílula ativa 4,8:1 e
  11,4:1; texto do glossário 4,8:1 e 7,7:1; faixa da home 4,6–5,0:1 e 7,5–12,6:1.
- Hierarquia de títulos sem salto (h1 → h2 → h3) em todas as páginas — o primeiro build acusou
  `h1 → h3` na anatomia e o `h2` "Os oito componentes" foi acrescentado.
- Tema escuro e claro conferidos nas páginas novas.

**O que ficou de fora, deliberadamente**

Fases 2 a 4 do plano original: diagramas vetoriais definitivos por conceito, fichas comparativas de
agentes com data de verificação, tutoriais por agente e política editorial de atualização do glossário.
A Fase 1 era a fundação conceitual, e é o que esta entrada entrega.

---

## Entry 032 — 2026-12-03 — Nome de exibição: "Agentes Acadêmicos"; identificador técnico intacto

**Status:** done (marca em produção); virada de domínio pendente de DNS

Decisão: o nome de exibição passa a ser **Agentes Acadêmicos**, igual em português e inglês — a marca
não se traduz, a tagline se traduz. O identificador técnico **não** muda: repositório `scholarskills`,
prefixo `SS-NNNN`, DOI depositados e as seis citações já publicadas, que continuam dizendo
"ScholarSkills" porque são registro de depósito, não rascunho.

**A mudança cobrou uma dívida.** O gerador tinha **12 pontos com o nome escrito à mão**, apesar da regra
de que um único helper alimenta marca, `<title>` e metadados: `og:site_name`, a marca do cabeçalho, dois
campos do JSON-LD, o `<h1>` do herói, o `isPartOf` das páginas de skill e quatro descrições de página.
Todos passaram a ler `site_name(hub, lang)`; as descrições deixaram de repetir a marca (dizem "neste
catálogo"). A prosa do `content.py` passou a usar o placeholder `{site}`.

**Endereço.** Domínio definitivo: `https://agentes.metodosdigitais.org/`. Enquanto o CNAME não resolve,
`site_url` permanece a URL de Pages — canônico apontando para domínio inexistente é pior que canônico
desatualizado. O build passou a:

- gerar `site/CNAME` quando `site_url` for domínio próprio;
- **apagar CNAME órfão** quando não for — arquivo esquecido no diretório faz o GitHub servir no domínio
  do arquivo e derruba a URL antiga;
- emitir canônico e sitemap da home na raiz (`/` e `/en/`), não em `/index.html`.

**Verificação.** 12 testes verdes; `--check` estável; CI `validate` e `hub` verdes; produção servindo
"Agentes Acadêmicos" em `<h1>` e `og:site_name`; cabeçalho medido em 1440, 1024, 768, 390 e 320 px sem
colisão entre marca e menu (a marca ocupa 166 px; altura do cabeçalho caiu de 149 para 109 px a 390 px,
porque o nome mais longo não força a terceira linha do menu).

**Pendente.** Criar o CNAME no DNS (`agentes` → `labhdufba.github.io`), trocar `site_url` no registry,
reconstruir (o `CNAME` aparece), e então definir o domínio próprio em Pages → Settings, com HTTPS
forçado. Só depois disso a marca nova e a URL nova coincidem.

---

## Entry 033 — 2026-12-03 — Repositório renomeado para `agentesacademicos`

**Status:** done, com uma perda conhecida

Repositório `LABHDUFBA/scholarskills` → **`LABHDUFBA/agentesacademicos`**. Site em
`https://labhdufba.github.io/agentesacademicos/`. O nome de exibição continua **Agentes Acadêmicos**;
o slug do repositório não aceita acento e ficou sem hífen por decisão do Leo.

Atualizados: `site_url` e `repo_url` no registry, os três fallbacks do gerador, os comandos de clone e
o link do rodapé, `prepare_deposit.py`, `CITATION.cff` e `README.md`.

**O que quebrou, medido:** a URL antiga de Pages (`/scholarskills/`) passou a **404** — o GitHub
redireciona o repositório (`github.com/LABHDUFBA/scholarskills` → **301**), mas não redireciona Pages
de projeto. Consequência: links para o site publicados antes de hoje ficam mortos até a virada para o
domínio próprio. As citações depositadas seguem resolvendo, porque apontam para Zenodo e para
`github.com`, não para Pages.

Também 404 a tentativa intermediária `/agentes-academicos/` — renomear duas vezes em uma hora deixa um
caminho morto a mais. Vale como argumento para o domínio próprio: uma vez que a URL não depende do
nome do repositório, renomeação deixa de ter custo público.

**Verificação:** 12 testes verdes, `--check` estável, CI `validate` e `hub` verdes; `/`,
`/entenda.html`, `/glossario.html` e `/en/glossary.html` respondem 200 no endereço novo; canônico e
sitemap apontando para `labhdufba.github.io/agentesacademicos/`; nenhuma ocorrência de
`agentes-academicos` restante no artefato.

---

## Entry 034 — 2026-12-03 — Virada para agentes.metodosdigitais.org

**Status:** done

O site passa a ser servido em **https://agentes.metodosdigitais.org/**, com HTTPS forçado. O DNS
(CNAME `agentes` → `labhdufba.github.io`, criado pelo Leo na zona `metodosdigitais.org`, no GoDaddy)
resolveu em poucos minutos; a virada foi feita depois da propagação, nunca antes.

**Ordem executada** — e a ordem é o conteúdo desta entrada:

1. `dig +short CNAME` confirmando o alvo (subdomínio é CNAME, não A record);
2. `site_url` no registry → rebuild → `site/CNAME` gerado pelo próprio build;
3. 12 testes verdes e `--check` estável, com canônico e sitemap já no domínio novo;
4. push e deploy verdes;
5. só então o domínio próprio em Pages → Settings (`cname`), e `https_enforced=true` depois de o
   certificado sair de `authorized` para `approved`.

**Verificação**

- `/`, `/entenda.html`, `/glossario.html`, `/en/glossary.html` e uma página de skill: **200** no domínio
  novo.
- `labhdufba.github.io/agentesacademicos/` → **301** para o domínio próprio; `http://` → **301** para
  `https://`; certificado **approved**; `https_enforced: true`.
- Canônico, `og:url` e sitemap em `https://agentes.metodosdigitais.org/`.
- Zero requisição em `http://` no artefato servido (nenhum conteúdo misto); `assets/img/labhd.png`,
  `sitemap.xml` e `robots.txt` respondem 200.
- Cabeçalho em 390 px: marca, menu (5 itens em uma linha) e CTA empilhados em três faixas, sem corte nem
  colisão — o comportamento é o mesmo de antes da troca de marca.

**Efeito colateral positivo:** com a URL desacoplada do nome do repositório, a próxima renomeação de repo
deixa de custar link público. As URLs antigas de Pages (`/scholarskills/`, `/agentes-academicos/`)
seguem 404 — não há como redirecionar caminho em `github.io`, e é por isso que o domínio próprio era a
solução, não um enfeite.

---

## Entry 035 — 2026-12-03 — Correções da crítica: contraste, cabeçalho mobile e filtros

**Status:** done (em produção)

A crítica com a skill impeccable (28/40, "Bom") produziu cinco problemas prioritários e uma lista de
observações menores. Esta entrada fecha os três P1 e o essencial dos P2.

**1. Contraste, a raiz era o token de estágio.** Cada cartão carregava `--stage-ink` (tinta escura) no
`style` embutido, e estilo embutido vence folha de estilo: no tema escuro, tinta escura sobre fundo
escuro media **1,6:1 a 2,5:1**. O build passou a emitir `--stage-ink-src` e a variante clara `--stage-d`;
a folha de estilo troca as duas no tema escuro. Mesmo tratamento para `--stage-soft`. Somam-se o skip
link (branco sobre `#86efac`, 1,4:1), os links do corpo em `--brand` (3,3:1 no branco) e os
micro-rótulos de 10,5–11,8 px. **Medido: 69 falhas → 0 no escuro; 11 → 0 no claro**, em cinco páginas.

**2. Cabeçalho mobile: de 149 px (PT) e 201 px (EN) para 61 px.** Menu recolhível com `aria-expanded`,
fechamento por Escape, ao clicar num link e ao alargar a tela; sem JS a navegação continua visível.
Medido em 320, 360, 390, 560, 768 e 900 px — 61 px em todas; desktop segue em 73 px.

**3. "Por onde começar" não desaparece mais.** Estava com `display:none` abaixo de 1000 px: o melhor
elemento de onboarding sumia justamente no celular. Agora empilha depois do hero.

**4. Sete controles antes do primeiro resultado.** No celular, os cinco selects ficam atrás de
"Refinar resultados (5)"; no desktop nada muda. Busca e contagem continuam visíveis.

**5. Hierarquia de títulos.** `<h4>` aberto com `</h3>` fechado nas 16 fichas (HTML desalinhado), e
`h1 → h3` nas páginas de conceitos. Corrigidos.

**Detector: 367 → 112 achados.** `low-contrast` 142 → 0; `skipped-heading` 34 → 0; `tiny-text` 31 → 6;
`undersized-ui-text` 48 → 0. Os 112 restantes são estéticos e deliberados: `side-tab` 93 (borda de
3 px à esquerda nos cartões, marca editorial do catálogo), `border-accent-on-rounded` 9, `em-dash` 6
(convenção editorial em português), `cramped-padding` 2, `kicker` 2.

**Verificação:** 12 testes verdes, `--check` estável, CI `validate` e `hub` verdes, produção 200 em `/`,
`/entenda.html` e `/conceitos.html`; teclado testado (Enter abre, Escape fecha, foco no botão); zero
overflow horizontal em todas as larguras; zero erro de console.

**Pendente:** redesenho da home (composição mais autoral) — exige `PRODUCT.md` antes, porque é mudança de
mundo visual, não de acabamento. Ficam também a repetição dos seis links do pacote na ficha, o peso
visual idêntico entre "disponíveis" e "no roadmap" e o detalhe do selo do LABHD no tamanho pequeno.

---

## Entry 036 — 2026-12-03 — Lockup do herói: selo, título e robô

**Status:** done (em produção)

Decisão do Leo: par flanqueando o título — selo do LABHD à esquerda, robô à direita — e o robô
em traço com um toque de verde claro no rosto.

**O ícone do Flaticon foi recusado.** O arquivo (id 6134346) é "filled outline" kawaii: contorno
preto grosso, azul dessaturado, orelhas coral, bochechas rosa, antena amarela. O site é verde,
preto e cinza, com ícones de traço fino; no mock o robô era o único elemento azul e rosa da
página. Além disso, o download gratuito do Flaticon exige crédito visível no site — dívida
editorial desproporcional para um enfeite. Nada foi incorporado.

**O robô é do projeto.** `robot_svg()` em `build_site.py`: SVG inline, `viewBox 0 0 48 48`,
traço 2,2 px em `currentColor`, visor preenchido com `--brand-soft` e olhos em `currentColor`.
Herdou o tema: no escuro fica verde claro sobre superfície escura, sem brilho.

**Composição.** `.hero-lockup` é um flex com o selo (48 px), o `h1` (`flex:0 1 auto`, para o
lockup abraçar o texto em vez de esticar até a borda) e o robô num medalhão de 48 px — mesmo
diâmetro do selo, anel de 1,5 px em `--brand-ink`, fundo `--surface`. Vãos de 14 px dos dois
lados, medidos: selo em x=177, h1 em x=239, robô em x=633, todos em y=166.

**Celular.** Abaixo de 560 px, selo e robô ocupam a linha acima do título (`order:3` no h1,
`margin-left:auto` no robô), em 38 px. Em 390 e 320 px: sem overflow, h1 em uma linha.

**Acessibilidade:** robô `aria-hidden` (decorativo), selo com `alt="LABHDUFBA"` (autoria).
O h1 continua sendo o único título da página.

---

## Entry 037 — 2026-12-03 — Robô no cabeçalho, na posição da coroa do Ilê Axé Map

**Status:** done (em produção)

Leo corrigiu o desenho da Entry 036: o robô não pertence ao herói, pertence ao cabeçalho — na mesma
posição que a coroa ocupa no Ilê Axé Map, isto é, logo à direita do título, fechando o conjunto
selo + nome.

**O que mudou.** O `h1` do herói voltou a ser texto simples. O robô entrou dentro do link da marca
(`.brand`), depois do `.brand-name`: selo do LABHD (38 px) → nome e subtítulo → robô. Tamanhos:
30 px no desktop (traço 3,1 para manter a leitura), 24 px abaixo de 560, 20 px abaixo de 430 e 18 px
abaixo de 360.

**Custo em espaço, resolvido por medição.** Com o robô, o cabeçalho de 390 px passava para duas linhas
por 3 px. Abaixo de 430 px o selo do LABHD sai do cabeçalho (nome e robô ficam) e abaixo de 340 px os
três controles diminuem. Resultado medido: 73 px no desktop e **61 px em 768, 430, 390, 360 e 320 px**,
sem overflow em nenhuma largura.

**Comparação com o Ilê Axé Map:** lá é `[selo] Ilê Axé Map [coroa] … ações`; aqui é
`[selo] Agentes Acadêmicos [robô] … ações`. Mesma gramática: emblema institucional, nome, símbolo
temático. A diferença é que a coroa encosta no lettering e o robô fica separado por 6 px, porque o
nosso bloco de nome tem duas linhas (nome + LABHDUFBA · UFBA).

---

## Entry 038 — 2026-12-03 — Lockup simétrico: robô como espelho do selo

**Status:** done (em produção, commit `081f2ae`)

A Entry 037 pôs o robô ao lado do nome. Faltava a simetria: Leo pediu o mesmo tamanho, a mesma
distância e o mesmo eixo do selo do LABHD. Esta entrada substitui o desenho da 037.

**O que mudou.** O robô passou a fechar a marca como espelho do selo: mesmo diâmetro (38 px no
desktop, 32 a 900, 30 a 430, 28 a 375, 24 a 320), mesmo vão até o nome e mesmo centro vertical —
delta de 0 px medido em 1440, 1024, 900, 768, 560, 430, 414, 393, 390, 375, 360, 344, 320, 300 e
280 px.

**O erro de método, registrado porque vai voltar.** A primeira tentativa igualava as caixas: 38 px
para os dois. Não funcionou porque o SVG carregava ~13% de respiro interno por lado — 5 px
invisíveis a 38 px. O selo é um disco cheio que ocupa a caixa inteira; o desenho do robô, não. A
solução foi recortar o `viewBox` para `2.45 1.5 43.1 43.1` (a tinta vai de 5,4 a 42,6 em x e de
1,5 a 44,6 em y, já contando o traço) e subir o traço de 3,1 para 3,6 para compensar a massa cheia
do selo. Mesma caixa, mesma tinta.

**A segunda lição: parar de perseguir pixels.** Cada largura entre 344 e 400 px quebrava o
cabeçalho por 1 a 5 px, e consertar uma quebrava a vizinha. A saída não foi mais um degrau de
media query, foi estrutural: abaixo de 560 px o cabeçalho fica em `flex-wrap:nowrap` e quem cede é
o nome, com reticências. O robô e os três controles nunca são cortados, e o cabeçalho nunca vai
para duas linhas. Em 344 px e 280 px o título abrevia — larguras que praticamente não ocorrem.

**Verificado em produção:** selo e robô com 38/38 px a 1440, 30/30 a 390, 24/24 a 320; delta
vertical 0; cabeçalho em 73 px no desktop e 61 px no móvel; sem truncamento em 390 e 320; sem
overflow horizontal.

---

## Entry 039 — 2026-12-03 — "Mande o link": o agente instala a skill

**Status:** done (em produção, commit `4d0e3a0`)

Leo corrigiu a premissa da Entry 038 anterior: o fluxo real não é "o agente lê o link e segue na
conversa". É **mandar o link e o próprio agente instalar** — baixar os arquivos para a pasta de
skills e passar a usar em toda sessão. A página "Como usar" abria com três passos técnicos de
`git clone` e cópia manual; foi reescrita em torno do gesto que as pessoas de fato fazem.

**Dois links, porque a diferença é real.** Cada ficha passou a mostrar dois endereços:

- **pasta** (`tree/main/<skill>`) — completo: `SKILL.md`, `scripts/`, `references/`,
  `requirements.txt`, `examples/`. Verificado na API do GitHub, não inferido.
- **SKILL.md** (`raw/main/<skill>/SKILL.md`) — só o texto das instruções; não leva os scripts, e as
  partes que dependem deles ficam de fora.

Mandar só a URL crua do `SKILL.md` é o erro fácil de cometer: o agente lê o método, mas não executa
o que depende de código. O rótulo de cada linha ("completo, com scripts" / "só as instruções") vem
antes da decisão, não depois.

**O que a página passou a dizer.** Três parágrafos: o que o link da pasta traz; o que o link do
`SKILL.md` não traz; e o caso do agente sem permissão de escrita, em que a leitura vale só para
aquela sessão. Fecha pedindo duas confirmações — onde os arquivos foram gravados e um resumo de três
linhas do que a skill manda fazer —, porque instalação sem confirmação é indistinguível de leitura
superficial.

**Achados de passagem.**

1. **57 apontamentos para o nome antigo do repositório** — 42 em `repository` e caminhos do registry,
   15 em `cd scholarskills/` nos blocos de instalação das 16 fichas. O GitHub redireciona, então nada
   quebrou visivelmente; mas `/raw/` num repo renomeado é frágil. O link cru agora deriva de
   `hub.repo_url`, não do campo por skill.
2. **O botão de copiar falhava em silêncio** quando o navegador nega acesso ao clipboard: o texto era
   selecionado, mas o rótulo não mudava, porque `data-fail` não existia e o fallback reescrevia o
   mesmo texto. Agora avisa "Texto selecionado — use Ctrl+C", e o valor copiado vem de
   `data-copy-text`, não do que está na tela — as URLs quebram nas barras com `<wbr>` sem corromper
   o endereço copiado.

**Verificado em produção:** bloco presente na ficha com os dois links corretos e os dois rótulos;
página abre em "O caminho curto"; CI verde no commit `4d0e3a0`; 12 testes passando; sem overflow em
1200, 900, 560 e 390 px.

---

## Entry 040 — 2026-12-03 — Pele "caderno de método" na home

**Status:** done (em produção, commits `1ec8b22` e `9849dd8`)

A home passou a usar a paleta e a tipografia testadas no protótipo `prototipo/`. A troca foi de pele,
não de conteúdo: títulos, textos, fichas, contagens e URLs continuam os mesmos; mudaram a superfície
(papel `#f5f3ec`, tinta `#101b15`, filete `#d8d5c8`), a escala do `h1` e o tratamento do herói.

**O painel direito deixou de ser onboarding e virou tese.** O antigo "Por onde começar" (três links
para conceitos, instalação e evidências) foi substituído pelo **percurso numerado** — pergunta,
método, ferramenta, evidência —, fechado por "Sem o passo 4, o passo 2 é opinião". O trilho de 2px é
desenhado uma vez em CSS puro (1,4 s) e o segmento final esmaece; com `prefers-reduced-motion` tudo
aparece já desenhado. Ele **não** lista as skills: com 16 entradas hoje e mais amanhã, uma lista ali
vira ruído, e o catálogo logo abaixo já faz esse trabalho.

**Tema escuro refeito.** Não é inversão automática: `--bg:#101b15`, `--surface:#152119`,
`--muted:#a3b2a8`, com `color-scheme` por tema para que barra de rolagem, campos e seleção acompanhem.
O trilho do percurso media 1,2:1 no escuro e sumia — passou a `color-mix(--link 42%)` a 2px.

**O que quebrou e foi consertado no caminho.**

1. **Duplicação no gerador.** Uma substituição casou duas vezes em `build_site.py` e duplicou um bloco
   de ~3 mil linhas; o build parou com `SyntaxError`. Restaurado de `HEAD` (2.962 linhas) e reaplicado
   só o ajuste pretendido. Nada se perdeu, mas o site ficou parado por alguns minutos.
2. **Ordem no celular.** Eu havia feito o percurso subir antes do título, achando que daria peso à
   tese. Leo viu e recusou: lia como cartão solto antes de o leitor saber que site era aquele. Voltou
   para depois dos parágrafos e CTAs (`9849dd8`).
3. **Cores herdadas do branco.** Cabeçalho e pílula do herói usavam `rgba(255,255,255,…)`, que
   flutuava sobre o papel. Passaram a `color-mix(var(--bg))` e `var(--surface)`.

**Verificado em produção:** home 200; `h1` a 56,16px em 1440; percurso com 4 estações; estatísticas em
4 colunas iguais; zero overflow em 390 e 1440; tema escuro trocado pelo próprio botão (`#101b15`);
ficha de skill e "Como usar" com a pele nova; 12 testes verdes; CI `success`.

## Entry 041 — 2026-12-04 — Aparato bibliográfico do percurso "Entenda"

**Status:** done

**O que entrou.** O percurso explicava muito e não citava ninguém. As oito páginas ganharam citação
autor–data no fim dos parágrafos substantivos, um bloco "Fontes desta página" e uma página central de
bibliografia. Nada de texto bibliográfico escrito à mão: os metadados vivem em
`registry/references.csl.json` e o build falha se a marca `[[cite:id]]` apontar para referência inexistente.

- `registry/references.csl.json` — 24 referências em quatro categorias: literatura acadêmica (12),
  relatórios e orientações institucionais (4), padrões abertos (3), documentação de fornecedores (5).
- `scripts/references.py` — formatação ABNT (PT) e APA 7 (EN) a partir do mesmo JSON, expansão das marcas,
  bloco de fontes por página e serialização do mapa.
- `/bibliografia.html` e `/en/bibliography.html` — entradas agrupadas por categoria, cada uma dizendo em
  quais páginas sustenta o quê.
- `registry/reference-map.json` — gerado no build: página, ordem, seção, função e fontes.
- 24 citações distribuídas: agentes (2), funcionamento (3), anatomia (5), tipos (2), escolha (5), limites (4),
  visão geral (1). Toda referência do JSON é citada em pelo menos uma página.

**Verificação das fontes.** Nenhum metadado veio de memória: 9 DOI conferidos na API do Crossref, 2 preprints
na API do arXiv, e as demais páginas abertas em navegador (Agent Skills, MCP, OSI, OWASP, Anthropic, OpenAI,
Google, Russell & Norvig, Wooldridge, livro do Bojie Li). A data de conferência — 4 de dezembro de 2026 —
aparece na página e em cada entrada. Dois endereços (OECD e COPE) bloqueiam acesso automatizado por Cloudflare;
o metadado da OECD foi confirmado pelo DOI no Crossref e o da COPE por espelhos institucionais que reproduzem
o position statement.

**Correções editoriais aplicadas.** Afirmações quantitativas sem fonte saíram ("a maior parte opera com
aprovação humana", "metade das falhas"); os oito componentes passaram a ser apresentados como esquema
analítico do site, não ontologia universal; "ferramentas mudam de versão por semana" virou "podem mudar
rapidamente"; "o modelo raciocina" virou "interpreta e propõe ações", inclusive no diagrama; a autoria segue
agora a formulação da COPE; e o card "Local" avisa que rodar na máquina não garante sigilo.

**Decisão de arquitetura.** O `reference-map.json` é gerado, não mantido à mão. Um mapa paralelo desatualiza
no primeiro parágrafo reescrito — e passa a mentir com aparência de rigor.

**Fichas de agentes.** A lista "Agentes que existem hoje" ganhou link para a página oficial de cada projeto
(hermes-agent.nousresearch.com, openclaw.ai, claude.com, developers.openai.com/codex, geminicli.com) e o
ícone oficial de cada um, normalizado a 64 px e exibido em moldura de 24 px. `assets/img/agents/` é
copiado pelo build — o `rglob` passou a preservar subpastas, que antes eram ignoradas.

**Rodada de integridade bibliográfica.** O renderizador passou a reconhecer os tipos do Crossref
(`journal-article`, `proceedings-article`) por conjunto normalizado, e não por lista solta — era isso que
engolia periódico, volume e páginas de Parasuraman, Amershi, Raji e Staufer. Edições viraram ordinais
(`2nd`, `4th`), versões de obra aberta viram `versão 3.0`. Localizadores eletrônicos entram como
`art. 186345` (Wang) e `art. 14045` (Walters e Wilder). ReAct passa a ser citado pela publicação da ICLR 2023,
com o preprint como nota. COPE adota 2024 — a data do registro no Crossref — com nota sobre a posição original
de 2023. O livro do Bojie Li entra pela edição brasileira (v3.0, tradução de Leonardo F. Nascimento). MCP fica
pinado em 2025-11-25, com nota de que a especificação vigente é posterior. Franklin e Graesser ganharam volume
(1193) e o título do proceedings; Russell e Norvig trazem a convenção de data (publicação 2020, copyright 2021);
Kapoor et al. está marcado como preprint. O `reference-map.json` passou a registrar os dois idiomas (42
ocorrências). Na bibliografia, documentação de fornecedor agora diz "Exemplifica", não "Sustenta", e a frase de
abertura perdeu a promessa de exaustividade.

**Pendente.** O glossário ainda não tem fonte canônica por verbete (exige componente expansível, não um item
de lista). Cline, Aider, Continue, Goose e OpenHands aparecem nomeados como não verificados na página de
escolha.

**Verificado:** 83 arquivos, 12 testes verdes, hash `edccb22e346742b4`.

## Entry 042 — 2026-12-04 — Correções da auditoria integral

**Status:** done

- **Links quebrados (P1).** O renderizador concatenava `/tree/main/<slug>` a um `repository` que em seis
  skills já terminava no diretório da skill. Resultado: `…/tree/main/x/tree/main/x`, 404 em 24 pontos.
  Agora há `repo_base()` e `repo_path()`: a raiz do repositório é calculada uma vez, o slug entra no máximo
  uma vez, e o caminho relativo que já vem com o slug não é prefixado de novo.
- **Sitemap.** Passou de 60 para 62 URLs, incluindo as duas bibliografias.
- **`<h1>` fora de `<main>` (P1).** 34 páginas — home e 33 fichas — tinham o título antes do marco principal,
  o que fazia o atalho "pular para o conteúdo" pular justamente a manchete. `<main>` agora abre antes do hero
  e do cabeçalho de ficha; uma página, um `<main>`.
- **Contagem do catálogo (P2).** As oito fichas do roadmap eram renderizadas duas vezes, com `data-skill`
  nas duas cópias: o filtro contava 24 resultados para 16 skills. As cópias do roadmap passaram a usar
  `data-roadmap` e a contagem estática segue a mesma fonte do filtro.
- **Texto.** "Trinta termos" (são 27) saiu; o glossário EN não afirma mais que execução local impede saída
  de dados; "o DOI de versão identifica a execução" virou "identifica a versão arquivada", em PT e EN.

**Não aplicado, e por quê.** Divergência de versão entre Zenodo e CFF (P2) exige novo depósito, não edição de
site. Traduções EN que perderam procedimento (P2) exigem reescrita de conteúdo a partir do PT — não é
substituição mecânica. Descrições de Codex e Gemini (P3) dependem de conferir a documentação dos dois
fornecedores na data. Maturidade divergente entre registry e frontmatter (P3) é decisão editorial de Leo.

**Verificado:** 89 arquivos, 12 testes verdes, hash `688ca84d832c0414`.

## Entry 043 — 2026-12-05 — Download direto na ficha: `.md` e `.zip`

**Status:** done

- **Defeito relatado por quem usou o site.** O endereço "pronto para colar" estava em `<code>`: parecia
  link, tinha botão de copiar ao lado e não levava a lugar nenhum. Agora é `<a>` com `target="_blank"`
  e afordância no hover (`border-color`/`color` para `--link`, sublinhado). A página *Como usar* repetia
  o defeito em outra forma: o exemplo era `…/tree/main/<skill>`, com o marcador literal, que responde
  404 — virou exemplo real (Zotero) e o texto diz que `<slug>` é o nome do diretório.
- **Download servido pelo domínio.** `download` só vale na mesma origem; em URL do GitHub o navegador
  ignora o atributo e abre o texto. O build passou a emitir `assets/downloads/<slug>/SKILL.md` e
  `assets/downloads/<slug>.zip` (SKILL.md + scripts + references + requirements) lendo o diretório da
  skill — não uma cópia editada à mão.
- **ZIP determinístico.** Data fixa (2020-01-01), ordem alfabética e nome do slug na raiz: dois builds
  seguidos produzem o mesmo arquivo, então o `--check` do CI continua verde. `*.zip` já está no
  `.gitignore`; o artefato nasce no build do Pages, não no histórico.
- **Botão só onde há pacote.** `dl_ok` exige `SKILL.md` no diretório da skill. Das 16 entradas do
  registry, 8 têm pacote (SS-0000, 0001, 0010–0015) e recebem os dois botões; as 8 planejadas
  (SS-0002–0009) seguem sem download — nenhuma delas tem diretório, `install`, `how_it_works` nem
  evidência, e `git log --all -- <slug>` está vazio: nunca existiram como pacote. Publicar botão ali
  seria prometer arquivo inexistente.

**Verificado:** 32 testes verdes (`unittest discover`), `build_site.py --check` → "site is up to date",
links relativos resolvidos em todas as 105 páginas geradas (0 quebrados), botões e endereços conferidos
no navegador em 1400/900/390 px nos dois temas (sem overflow horizontal; `aria`/`download` presentes).
Hash do build: `c79074ca6f4b89c0`.

**Pendente, e por quem.** Os oito pacotes do roadmap exigem escrita de método (SKILL.md, testes,
`RESULTS.md`), decisão editorial de escopo e maturidade — não são download que se ligue por configuração.

## Next steps (ordered)

1. ~~Operator authorises repository creation (private first)~~ — done, private repository exists.
2. Operator confirms Ricardo Sodré's GitHub account, then invitation is sent.
3. Operator authorises making the repository public, and decides the long-term home
   (`LABHDUFBA/scholarskills` vs. a `ScholarSkills` organisation vs. `LABHDUFBA`).
4. ~~Operator decides the hub hosting route~~ — public repository, Pages via Actions, site live.
5. ~~Deposit route chosen~~ — GitHub–Zenodo integration. Pending: enable the repository switch, then a new release.
5. Sandbox deposit executed with a sandbox token; DOI never presented as scientific.
6. Production release authorised; version DOI and concept DOI recorded separately in
   `registry/registry.json`.
