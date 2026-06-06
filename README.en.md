# Idea2Site

<p align="center">
  <img src="assets/readme/hakimi-workshop.png" alt="Hakimi website workshop mascot" width="420">
</p>

<h2 align="center">Idea2Site —— Personal Blog Workshop</h2>

<p align="center">
  <a href="README.md">中文</a> | <strong>English</strong>
</p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-v1.0.0-brightgreen">
  <img alt="license" src="https://img.shields.io/badge/license-Apache--2.0-blue">
  <img alt="skills" src="https://img.shields.io/badge/skills-11-blue">
  <img alt="static first" src="https://img.shields.io/badge/static--first-HTML%2FCSS%2FJS-2ea44f">
  <img alt="deploy targets" src="https://img.shields.io/badge/deploy-GitHub%20Pages%20%7C%20Cloudflare%20Pages-6f42c1">
</p>

> Turn an idea, a note, or a reference website into a personal blog that feels like yours.

Have you ever wanted a personal website for your work, writing, projects, life notes, or job search, but backed away as soon as the stack appeared: VuePress, React, Next.js, Astro, themes, plugins, build steps, deploy settings, and long-term maintenance?

Then AI agents arrived. You may have asked Codex or Claude Code:

```text
Build me a personal blog. Make it look nice.
```

or:

```text
This blog looks good. Make me one just like it.
```

And the result was probably familiar: purple-blue gradients, cards inside cards, generic modern UI, and a reference-site recreation that copied the surface but missed the mood.

Maybe all you wanted was simple:

> I just need a place for my portfolio and articles. Why is this so hard?

This skill suite starts from that question. Its goal is to lower the barrier to personal website building, so an agent can actually help you create, refine, check, and publish a personal site instead of only generating another template-looking page.

## What Is This Skill?

Personal Blog Workshop is a set of static personal website skills for Codex, Claude Code, and other AI agents. Give it a rough direction, a website you like, a folder of Markdown or Word drafts, or simply say "I want a blog." It helps choose a style, build pages, organize posts, and then check paths, encoding, privacy residue, and publishing risk.

Static HTML / CSS / JavaScript is intentional. For agents, plain static sites are easier to read and edit: pages, styles, and assets are visible and direct. The agent does not need to fight dependency installation, build failures, theme configuration, or routing abstractions before doing the work that matters: making the site feel like you, placing the writing correctly, checking links, and preparing it for publication.

You can say: "I want a personal blog, but I do not have a clear idea yet." It can use `search-blog-theme` to suggest suitable directions.

You can say: "I like something natural, quiet, and relaxing." It can use `find-style-references` to find personal sites with a similar mood and ask which one you prefer.

You can send a screenshot and say: "Change this part. Add a subtle flame-like motion." It can use `edit-site-part` to refine a local detail.

You can say: "Looks good. Publish it." It can use `publish-static-site` to guide you through publishing to a static hosting platform.

In short, this skill turns your agent into a Blog Master: useful whether you have no idea yet, have an idea but cannot implement it, or already have a blog and want to keep maintaining it.

中文 README: [README.md](README.md)

## What It Can Do

- Start from one sentence and produce a usable personal website.
- Recreate the visual direction of a reference site, screenshot, or template.
- Generate zero-dependency static output with HTML / CSS / JavaScript by default.
- Replace profile text, projects, links, contact info, and metadata.
- Convert Markdown, Obsidian notes, Word drafts, or old HTML into blog posts.
- Create common structures such as home, post list, post detail, about, and project pages.
- Check paths, encoding issues, broken links, privacy leaks, deploy roots, and mobile layout problems.
- Prepare publishing to GitHub Pages or Cloudflare Pages.

## Best Practice

**Codex is recommended for the full workflow because it can pair Browser and Computer Use.**

Give Codex or Claude Code your goal, source material, and preferences:

```text
@browser/from-idea-to-personal-site Build me a personal blog.

I want a quiet technical style suitable for research notes.
My material is in notes/, with several Markdown files.
Generate a locally openable static site first, then check whether it is ready for Cloudflare Pages.
```

More specific:

```text
@browser/copy-website-style Use https://example.com as a style reference,
but replace all content with editable placeholders for my personal homepage.
Output plain static HTML/CSS/JS and make sure index.html can be opened directly.
```

For a focused edit:

```text
@browser/edit-site-part [screenshot] Change this part. Keep the effect subtle.
I want it to feel more like a technical blog homepage, not a marketing landing page.
```

When the site is ready:

```text
@computer/publish-static-site Help me publish this site to Cloudflare Pages.
```

## Skill Details

| Skill | Use it when | Main output |
|---|---|---|
| `from-idea-to-personal-site` | You want an end-to-end route from idea/reference/content to a validated site and optional publishing prep | Full workflow routing and handoff |
| `search-blog-theme` | The visual direction is unclear and you need theme or style candidates | 3-5 theme directions and a recommendation |
| `find-style-references` | A direction exists, but needs real website/template references before building | References, browser observations, and an implementation-ready design brief |
| `make-personal-site` | You want an original zero-dependency static personal site | HTML / CSS / JS pages, assets, and `EDITING.md` |
| `copy-website-style` | You provide a URL, screenshot, template, or design to recreate | Static style recreation with user-owned or placeholder content |
| `personalize-site` | A generated site needs identity, bio, links, projects, or metadata replaced | User-owned content and source/demo residue cleanup |
| `add-blog-posts` | You want to import Markdown, Obsidian, Word, old HTML, images, math, or links | New or updated post pages, indexes, assets, and editing notes |
| `edit-site-part` | You want a focused change to one section, component, style block, copy block, or interaction | Small scoped edit with same-area verification |
| `review-static-site` | A static site needs QA before handoff or publishing | Static audit, browser checks, pass/fail results, or fixes |
| `publish-static-site` | You want publishing guidance for GitHub Pages or Cloudflare Pages | Deployment settings, config files, manual steps, or a live URL |
| `build-personal-site` | The agent needs internal routing between the above skills | Route decisions and repair-loop coordination |

## Common Flows

Idea to local site:

```text
from-idea-to-personal-site
  -> search-blog-theme, if direction is unclear
  -> find-style-references
  -> make-personal-site
  -> personalize-site, if personal material is provided
  -> review-static-site
```

Use this when you only have a vague idea, such as "I want a quiet technical blog" or "I need a place for my work and writing." The agent finds direction and references, builds a locally openable static site, inserts personal material if provided, and runs a basic review.

Reference site to personal site:

```text
from-idea-to-personal-site
  -> copy-website-style
  -> personalize-site
  -> add-blog-posts, if writing is provided
  -> review-static-site
```

Use this when you have found a website, screenshot, or template you like and want a version with a similar mood but your own content. The agent studies the reference, rebuilds the style as static files rather than copying source code, replaces identity and posts, and checks paths and publishing risk.

Existing site plus new posts:

```text
add-blog-posts
  -> review-static-site
```

Use this when you already have a static blog and only want to keep adding content. The agent can import Markdown, Obsidian notes, Word drafts, or old HTML while preserving the current article style, index structure, and asset paths.

Before publishing:

```text
review-static-site
  -> publish-static-site
```

Use this when the site looks ready for GitHub Pages or Cloudflare Pages. The agent checks the deploy root, entry file, internal paths, privacy residue, and obvious display issues before helping with platform-specific publishing steps.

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

## Installation

Ask Codex or Claude Code:

```text
Install the from-idea-to-personal-site skill from GitHub.
```

For project-local installation, ask:

```text
Install it in this project.
```

## Quality Checks

Main checks:

- Direction: the theme or reference is specific enough to build.
- Structure: required page types exist; blog sites include list and detail pages.
- Content: user-provided identity appears in intended areas; copied-source identity and demo residue are removed.
- Paths: site-local paths are page-relative by default, including nested pages and JavaScript-generated links.
- Browser: an actually available interactive browser tool is used first; the agent must not pretend browser verification happened when no browser tool is available.
- Privacy: deploy roots do not contain `.env`, credentials, private keys, tokens, local absolute paths, or temporary files.
- Publishing: deploy root is known, contains `index.html`, and has passed review or has explicit accepted risks.

## Publishing Principles

- Do not publish before `review-static-site` unless the user explicitly accepts the risk.
- Do not use deployment to hide broken local paths.
- Do not push, create repositories, create projects, upload files, bind domains, or change DNS without explicit user permission.
- Prefer simple static hosting for this version.
- Prefer Cloudflare Pages or GitHub Pages for plain static personal sites unless the user has another preference.

## Recommended Pairing

- [Ilm-Alan/frontend-design](https://github.com/Ilm-Alan/frontend-design)
- [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)

## License

Apache-2.0
