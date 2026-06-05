# Personal Site Skill Suite

![Skills](https://img.shields.io/badge/skills-11-blue)
![Static first](https://img.shields.io/badge/static--first-HTML%2FCSS%2FJS-2ea44f)
![Validation gated](https://img.shields.io/badge/review-gated-brightgreen)
![Deploy targets](https://img.shields.io/badge/deploy-GitHub%20Pages%20%7C%20Cloudflare%20Pages%20%7C%20Netlify%20%7C%20Vercel-6f42c1)

![Idea to personal site workflow](assets/readme/hero-workflow.png)

A focused Agent Skills suite for taking a personal website or blog from an idea, reference page, or writing archive to a validated plain static site, and optionally to GitHub Pages, Cloudflare Pages, Netlify, or Vercel.

The default target is simple on purpose: HTML, CSS, and JavaScript that can be opened directly, served over local HTTP, and deployed as static files. The suite is designed for personal blogs, portfolios, research homepages, digital gardens, note sites, and style recreations.

Chinese README: [README.zh-CN.md](README.zh-CN.md)

## Why This Exists

Most personal-site generators make the user pick a framework first. This suite starts from the user's actual intent:

- "I want a distinctive personal blog."
- "Copy the style of this site, but make it mine."
- "Turn these Obsidian notes or Word drafts into posts."
- "Check whether this site can be published."
- "Deploy this static site to GitHub Pages or Cloudflare Pages."

The skills split that journey into small, auditable stages. Each stage has inputs, outputs, boundaries, and a success gate. If a gate fails, the agent routes back to the smallest skill that can fix it.

## Workflow At A Glance

```mermaid
flowchart LR
    idea["Idea / reference / drafts"]
    theme["Search theme"]
    refs["Find style references"]
    build["Make or copy static site"]
    personalize["Personalize identity"]
    posts["Add posts"]
    review{"Review gate"}
    publish["Publish or prepare deploy"]
    handoff["Handoff"]

    idea --> theme --> refs --> build --> personalize --> posts --> review
    build --> review
    personalize --> review
    posts --> review
    review -- pass --> publish --> handoff
    review -- fix --> build
```

## Ecosystem Notes

This README and suite structure were designed after comparing several active public skill projects:

- [openai/skills](https://github.com/openai/skills): clear standard framing, minimal repository README, install guidance, and catalog-style distribution.
- [anthropics/skills](https://github.com/anthropics/skills): self-contained skill folders with `SKILL.md` frontmatter and examples for creating basic skills.
- [togethercomputer/skills](https://github.com/togethercomputer/skills): lean `SKILL.md` files plus `references/`, `scripts/`, and `agents/openai.yaml` for product-grade, multi-agent compatibility.
- [claude-office-skills/skills](https://github.com/claude-office-skills/skills): user-friendly category tables, direct-link usage, and practical workflow orientation.
- [Gentleman-Programming/Gentleman-Skills](https://github.com/Gentleman-Programming/Gentleman-Skills): community-friendly skill inventory, triggers, installation paths, and contribution model.
- [kid-sid/codex-spellbook](https://github.com/kid-sid/codex-spellbook): validation scripts, install verification, and a stronger "operational toolkit" posture.
- [reachmeshailesh-boop/codex-skill-pack](https://github.com/reachmeshailesh-boop/codex-skill-pack): compact skill pack README with install options and example prompts.
- [Agent Skills specification](https://agentskills.io/): portable skill-folder format, progressive disclosure, optional scripts/references/assets, and cross-client reuse.

What this suite borrows:

- A small root README that explains the product value and skill map.
- Lean `SKILL.md` files with detailed rules pushed into `references/` or scripts when needed.
- `agents/openai.yaml` metadata for every skill.
- A visible inventory so users know which skill to invoke.
- Validation scripts and fixtures so the suite can be checked after edits.
- Explicit safety gates for publishing, privacy residue, path compatibility, and source readability.

What this suite intentionally does differently:

- It is not a general skill marketplace. It is a narrow, opinionated workflow for personal websites.
- It treats `review-static-site` as a hard quality gate instead of an optional polish step.
- It defaults to zero-dependency static output before introducing frameworks.
- It checks that sites work when opened directly, not only through a local server.

## Skill Map

| Skill | Use it when | Main output |
|---|---|---|
| `from-idea-to-personal-site` | The user wants a one-click or end-to-end path from idea/reference/content to a validated site and optional deployment | Full pipeline route and handoff |
| `search-blog-theme` | The user needs a visual direction, theme, style references, or template candidates | 3-5 validated theme directions and a recommendation |
| `find-style-references` | A direction exists, but needs real website/template references before building | 4-8 references, browser observations, and build-ready design brief |
| `make-personal-site` | The user wants an original zero-dependency static personal site | Plain HTML/CSS/JS site with pages and `EDITING.md` |
| `copy-website-style` | The user gives a URL, screenshot, template, or design to recreate | Static style recreation with replaced/placeholder personal content |
| `personalize-site` | A generated site still needs the user's identity, bio, links, projects, or metadata | User-owned content and source/demo residue cleanup |
| `add-blog-posts` | The user wants to import Markdown, Obsidian notes, Word drafts, old HTML posts, images, math, or links | New/updated post pages, indexes, assets, and notes |
| `edit-site-part` | The user wants a focused change to one section, component, style, copy block, or interaction | Small scoped edit with same-region browser verification |
| `review-static-site` | A static site needs QA before handoff or publishing | Static audit, browser checks, pass/fail findings or fixes |
| `publish-static-site` | The user wants deployment guidance or publishing to GitHub Pages, Cloudflare Pages, Netlify, or Vercel | Deployment settings, config, manual steps, or live URL |
| `build-personal-site` | The agent needs lower-level route coordination between the above skills | Route decision and repair loop coordination |

## Skill Topology

```mermaid
flowchart TD
    entry["from-idea-to-personal-site"]
    router["build-personal-site"]
    search["search-blog-theme"]
    refs["find-style-references"]
    make["make-personal-site"]
    copy["copy-website-style"]
    personalize["personalize-site"]
    posts["add-blog-posts"]
    edit["edit-site-part"]
    review{"review-static-site"}
    publish["publish-static-site"]

    entry --> router
    router --> search
    router --> refs
    router --> make
    router --> copy
    router --> personalize
    router --> posts
    router --> edit
    search --> refs
    refs --> make
    make --> review
    copy --> review
    personalize --> review
    posts --> review
    edit --> review
    review --> publish
```

## Typical Pipelines

Idea to local site:

```text
from-idea-to-personal-site
  -> search-blog-theme, if direction is unclear
  -> find-style-references
  -> make-personal-site
  -> personalize-site, if user materials exist
  -> review-static-site
```

Reference site to personal site:

```text
from-idea-to-personal-site
  -> copy-website-style
  -> personalize-site
  -> add-blog-posts, if writing is supplied
  -> review-static-site
```

Chosen style to original site:

```text
find-style-references
  -> make-personal-site
  -> review-static-site
```

Existing site plus new posts:

```text
add-blog-posts
  -> review-static-site
```

Publish-ready flow:

```text
review-static-site
  -> publish-static-site
```

![Generated personal site mockup](assets/readme/site-preview-mockup.png)

## Repository Structure

```text
.agents/
  skills/
    from-idea-to-personal-site/
    search-blog-theme/
    find-style-references/
    make-personal-site/
    copy-website-style/
    personalize-site/
    add-blog-posts/
    edit-site-part/
    review-static-site/
      scripts/static_site_check.py
    publish-static-site/
      references/
    build-personal-site/
scripts/
  validate_skill_suite.py
tests/
  fixtures/
    valid-static-site/
    root-absolute-broken-site/
    privacy-leak-site/
```

Generated demo output should stay outside the published repository unless it has been explicitly reviewed for privacy. Temporary exploration folders are not part of the skill API.

## Installation

For a project-local Codex setup, copy or keep the skills under:

```text
<your-project>/.agents/skills/
```

For a user-level setup, copy the skill folders into the skills directory used by your agent client. For Codex-style layouts this is usually:

```text
~/.codex/skills/
```

or:

```text
~/.agents/skills/
```

Exact locations vary by client. The skills themselves follow the standard `SKILL.md` folder format, so they can be adapted to other Agent Skills-compatible clients.

## Example Prompts

```text
Use $from-idea-to-personal-site to turn my idea into a validated personal blog and prepare publishing.
```

```text
Use $search-blog-theme. I want a distinctive personal website template with a strong visual identity.
```

```text
Use $find-style-references to find real website references for a natural technical personal blog.
```

```text
Use $copy-website-style to recreate the style of https://example.com, but replace all personal identity content with editable placeholders.
```

```text
Use $add-blog-posts to import these Obsidian Markdown notes into the current static blog.
```

```text
Use $review-static-site to check whether site/ is ready for Cloudflare Pages.
```

## Quality Gates

The suite treats validation as part of the product, not as a final afterthought.

![Static site validation gates](assets/readme/validation-gates.png)

Main gates:

- Direction gate: the theme or reference is specific enough to build.
- Reference gate: taste words have been searched from multiple angles and grounded in at least 3 inspected strong references when possible before an original build.
- Structure gate: required page types exist; blog sites include list and detail pages.
- Content gate: user-provided identity appears in intended areas; copied-source identity is removed.
- Path gate: site-local paths are page-relative by default, including nested pages and JavaScript-generated links.
- Encoding gate: source files are valid UTF-8 and readable, not browser-recovered mojibake.
- Browser gate: an actually available interactive browser tool is used first when it is exposed in the current turn's callable tool list. In Codex this may be the Browser/in-app browser plugin when routed into the turn. If it is not callable, the agent must not pretend browser validation happened; it should ask the user to enable/invoke the tool or fall back to Playwright/screenshots/static checks and state the limitation.
- Privacy gate: deploy roots do not contain `.env`, credentials, private keys, tokens, local filesystem paths, or temp artifacts.
- Publishing gate: the deploy root is known, contains `index.html`, and has passed review or has explicit accepted risks.

## Validation

Validate the skill suite itself:

```text
python scripts/validate_skill_suite.py --strict
```

Validate the bundled static-site checker:

```text
python .agents/skills/review-static-site/scripts/static_site_check.py tests/fixtures/valid-static-site
```

Expected negative fixtures:

```text
python .agents/skills/review-static-site/scripts/static_site_check.py tests/fixtures/root-absolute-broken-site
python .agents/skills/review-static-site/scripts/static_site_check.py tests/fixtures/privacy-leak-site
```

Both negative fixtures should fail. They exist to make sure root-absolute path errors and privacy leaks stay detectable.

## Publishing Philosophy

Publishing is intentionally gated:

- Do not deploy before `review-static-site` runs, unless the user explicitly accepts the risk.
- Do not use deployment to hide broken local paths.
- Do not push, create repositories, create projects, upload files, bind domains, or change DNS without explicit user permission.
- Prefer simple static hosting for this version.
- Prefer Cloudflare Pages or GitHub Pages for plain static personal sites unless the user has a different platform preference.

## Design Principles

- Start from the user's goal, not from a framework.
- Keep plain static output as the default.
- Make personal sites useful on the first screen; do not turn them into marketing landing pages.
- Replace copied identity by default when recreating a reference site.
- Use editable placeholders when the user has not supplied personal facts.
- Keep each skill narrow enough to test and repair.
- Keep deterministic checks in scripts where possible.

## License

Add a license before distributing this repository publicly.
