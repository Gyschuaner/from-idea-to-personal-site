# Idea2Site

<p align="center">
  <img src="assets/readme/hakimi-workshop.png" alt="哈基米建站工坊图标" width="420">
</p>

<h2 align="center">Idea2Site —— 个人博客妙妙工坊</h2>

<p align="center">
  <strong>中文</strong> | <a href="README.en.md">English</a>
</p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-v1.0.0-brightgreen">
  <img alt="license" src="https://img.shields.io/badge/license-Apache--2.0-blue">
  <img alt="skills" src="https://img.shields.io/badge/skills-11-blue">
  <img alt="static first" src="https://img.shields.io/badge/static--first-HTML%2FCSS%2FJS-2ea44f">
  <img alt="deploy targets" src="https://img.shields.io/badge/deploy-GitHub%20Pages%20%7C%20Cloudflare%20Pages-6f42c1">
</p>

> 把一个想法、一份笔记、一个参考网站，变成属于自己的个人博客。

你是不是经常想做一个个人网站，存放你的作品、记录你的生活、留存你的思考，或者只是给找工作多一个能展示自己的地方？但是一看到复杂的框架 VuePress、React、Next.js、Astro，一想到要一系列繁琐的部署步骤等等等等就望而却步？维护个人网站又非常麻烦，想法只是在脑海中又迟迟难以落地？

当你有了 Codex / Claude Code 等各种 AI Agent 后，你曾经也说过：“帮我做一个个人博客，要漂亮一点的”，“这个博客的风格看起来不错，你做一个一模一样的吧。”但是无一例外，都是蓝紫配色、框里套框。复刻参考站时，也常常只学到了表面，气质差得很远。

你说：“我只是想找个地方能放我的作品集，能放我的文章，有这么难吗？”

这个 skill 就是从这个问题出发的。它的初衷很简单：降低个人建站的门槛，让 Agent 不只是生成一个看起来像模板的页面，而是真的能帮你做出、改好、检查并发布一个属于你的个人网站。

## 这个 Skill 是什么？

个人博客妙妙工坊是一套给 Codex / Claude Code / AI Agent 用的静态个人网站 skills。你可以把它当成一个会做小站的搭子：你给它一个大概方向、一个喜欢的网站、一堆 Markdown / Word 草稿，或者只是说“我想做个博客”，它会帮你选风格、搭页面、整理文章，最后再检查路径、乱码、隐私泄漏和发布风险。

对 Agent 来说，纯静态站点更容易读懂和修改：页面在哪里、样式在哪里、资源在哪里，都清清楚楚。它不需要先解决依赖安装、构建失败、主题配置、路由抽象这些问题，可以把注意力放在真正重要的事情上：这个站是不是像你、文章有没有放好、链接能不能打开、发布前有没有风险。

你可以对他说：“我想做一个个人博客，但是我还没有什么想法。”它会调用 `search-blog-theme` skill 给你推荐一些合适的网站。

你也可以对他说：“我喜欢自然、安静的氛围，有一种点进去就能放空心情、无忧无虑的感觉。”它会调用 `find-style-references` skill，来帮你找一些相同主题风格的个人博客，然后问你更喜欢哪一个。

“我想修改这一块，加一点动效，比如火焰轻微摇曳的样子。”然后你截了一张图给他，告诉他具体要改哪里，它会调用 `edit-site-part` skill，帮助你修改局部的细节。

“改完了，我觉得不错，发布吧。”它会调用 `publish-static-site` skill，告诉你发布静态网站的基本流程，手把手教你如何发布，让全世界人都能欣赏到你的杰作。

总而言之，这就是一款能让你的 Agent 变成一位 Blog Master 的 skill。无论你是不是还没有什么想法，或者是有一点想法但是受限于技术无法落地，或者是已经有了个人博客但是还想继续维护，这款 skill 都很适合你。

English README: [README.en.md](README.en.md)

## 它能做什么

- 从一句想法开始，做出一个可用的个人网站。
- 根据参考网站、截图或模板复刻视觉风格。
- 生成零依赖静态站点，默认用 HTML / CSS / JavaScript。
- 替换个人简介、项目、链接、联系方式和站点元信息。
- 把 Markdown、Obsidian 笔记、Word 草稿或旧 HTML 文章整理成博客文章。
- 补齐首页、文章列表页、文章详情页、关于页、项目页等常见结构。
- 检查路径、乱码、断链、隐私泄漏、发布目录和移动端显示问题。
- 准备发布到 GitHub Pages 或 Cloudflare Pages。

## Best Practice

**推荐使用 Codex 以获得最完整的流程体验，因为它可以配合 Browser 和 Computer Use。**

把你的目标、素材和偏好直接丢给 Codex 或 Claude Code。例如：

```text
@浏览器/from-idea-to-personal-site 帮我做一个个人博客。

我希望风格偏安静、技术感、适合写研究笔记。
素材在 notes/ 目录里，里面有几篇 Markdown。
先生成本地可打开的静态网站，最后帮我检查能不能发布到 Cloudflare Pages。
```

也可以更具体一点：

```text
@浏览器/copy-website-style 参考 https://example.com 的风格，
但内容全部换成我的个人主页占位信息。
输出为纯静态 HTML/CSS/JS，并保证可以直接打开 index.html。
```

如果已经有站点，只想改一小块：

```text
@浏览器/edit-site-part [截图]修改这个地方，不要太多效果。
我想让它更像一个技术博客首页，不要营销 landing page 的感觉。
```

完成了想发布网站：

```text
@电脑/publish-static-site 帮我发布这个网站到 Cloudflare Pages。
```

## Skill Details

| Skill | 什么时候用 | 主要输出 |
|---|---|---|
| `from-idea-to-personal-site` | 想从想法、参考、素材一路做到可验证站点，甚至准备发布 | 完整流程路由和最终交付 |
| `search-blog-theme` | 还没确定视觉方向，需要主题、风格或模板候选 | 3-5 个主题方向和推荐方案 |
| `find-style-references` | 已经有大致方向，但建站前还需要真实网站或模板参考 | 参考网站、浏览观察和可实现的设计 brief |
| `make-personal-site` | 想做一个原创的零依赖静态个人站 | HTML / CSS / JS 页面、资源和 `EDITING.md` |
| `copy-website-style` | 给了 URL、截图、模板或设计，希望复刻风格 | 静态风格复刻站，内容替换为用户信息或占位内容 |
| `personalize-site` | 生成站点还需要替换身份、简介、链接、项目或 metadata | 属于用户自己的内容，并清理原站/demo 残留 |
| `add-blog-posts` | 要导入 Markdown、Obsidian、Word、旧 HTML、图片、公式或链接 | 新增或更新文章页、索引、资源和编辑说明 |
| `edit-site-part` | 只想改一个区域、组件、样式、文案或轻量交互 | 小范围修改，并回到同一区域验证 |
| `review-static-site` | 交付或发布前要检查静态站质量 | 静态审计、浏览器检查、pass/fail 结果或修复建议 |
| `publish-static-site` | 想发布到 GitHub Pages 或 Cloudflare Pages | 部署设置、配置文件、手动步骤或线上 URL |
| `build-personal-site` | Agent 内部需要判断下一步该用哪个子 skill | 路由决策和修复循环协调 |

## 常见流程

从想法到本地站点：

```text
from-idea-to-personal-site
  -> search-blog-theme，如果方向还不清楚
  -> find-style-references
  -> make-personal-site
  -> personalize-site，如果提供了个人材料
  -> review-static-site
```

适合你只有一个模糊想法的时候。比如“我想做一个安静一点的技术博客”“我想有个地方放作品和文章”。Agent 会先帮你找方向和参考，再生成一个本地可打开的静态站点；如果你提供了个人简介、项目或文章，它也会顺手替换进去，最后做一次基础检查。

从参考网站到个人站：

```text
from-idea-to-personal-site
  -> copy-website-style
  -> personalize-site
  -> add-blog-posts，如果提供了文章
  -> review-static-site
```

适合你已经看到一个喜欢的网站、截图或模板，想做一个“气质相近，但内容属于我”的版本。Agent 会先分析参考风格，再用纯静态方式重新实现，而不是直接照搬原站代码；随后把身份信息、项目、文章等内容替换成你的，最后检查页面、路径和发布风险。

已有站点，新增文章：

```text
add-blog-posts
  -> review-static-site
```

适合你已经有一个静态博客，只是想继续更新内容。你可以给它 Markdown、Obsidian 笔记、Word 草稿或旧 HTML 文章，Agent 会尽量沿用当前站点的文章样式、索引结构和资源路径，把新文章自然地接进去，然后检查有没有断链、乱码或格式问题。

发布前：

```text
review-static-site
  -> publish-static-site
```

适合站点已经基本满意，准备发到 GitHub Pages 或 Cloudflare Pages 之前。Agent 会先检查发布目录、入口文件、站内路径、隐私残留和明显显示问题；确认风险后，再帮你整理对应平台的发布步骤或配置。

## 目录结构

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

## 如何安装

对 Codex / Claude Code 说：“帮我安装一下 GitHub 上的 from-idea-to-personal-site skill。”

如果要装在当前项目下，就说：“在这个项目下帮我安装。”

## 质量检查

主要检查项：

- 方向检查：主题或参考是否具体到可以开始实现。
- 结构检查：需要的页面类型是否存在；博客类站点是否有列表页和文章详情页。
- 内容检查：用户提供的身份信息是否放在正确位置；原站身份和 demo 残留是否清理掉。
- 路径检查：站内路径默认使用页面相对路径，包括嵌套页面和 JS 动态生成链接。
- 浏览器检查：优先使用当前可调用的交互式浏览器工具；没有浏览器工具时，不能假装已经做过浏览器验证。
- 隐私检查：发布目录里不能有 `.env`、凭据、私钥、token、本机绝对路径或临时文件。
- 发布检查：部署根目录明确，包含 `index.html`，并且已经通过 review 或明确接受风险。

## 发布原则

- 除非用户明确接受风险，否则发布前必须经过 `review-static-site`。
- 不用部署去掩盖本地路径问题。
- 未经用户明确授权，不 push、不建仓库、不建项目、不上传文件、不绑定域名、不改 DNS。
- 当前版本优先简单静态托管。
- 如果用户没有平台偏好，纯静态个人站优先考虑 Cloudflare Pages 或 GitHub Pages。

## 推荐联合使用

- [Ilm-Alan/frontend-design](https://github.com/Ilm-Alan/frontend-design)
- [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)

## License

Apache-2.0
