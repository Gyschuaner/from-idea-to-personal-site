# Personal Site Skill Suite

![Skills](https://img.shields.io/badge/skills-11-blue)
![Static first](https://img.shields.io/badge/static--first-HTML%2FCSS%2FJS-2ea44f)
![Validation gated](https://img.shields.io/badge/review-gated-brightgreen)
![Deploy targets](https://img.shields.io/badge/deploy-GitHub%20Pages%20%7C%20Cloudflare%20Pages%20%7C%20Netlify%20%7C%20Vercel-6f42c1)

![从想法到个人网站的流程图](assets/readme/hero-workflow.png)

这是一套面向个人网站和个人博客的 Agent Skills：从一个想法、一个参考网站、一套模板，或者一批 Markdown/Obsidian/Word 文章出发，生成可验证的纯静态个人站，并可进一步准备或发布到 GitHub Pages、Cloudflare Pages、Netlify、Vercel。

默认目标很朴素：HTML、CSS、JavaScript。它应该能直接双击打开，也能用本地 HTTP 预览，还能作为静态文件部署。适合个人博客、作品集、研究主页、数字花园、笔记站、链接页，以及参考网站风格复刻。

English README: [README.md](README.md)

## 为什么做这个

很多个人站生成流程一上来就让用户选框架。我们这套 skill 的出发点不是框架，而是用户真正想做什么：

- “我想要一个有特点的个人博客。”
- “照着这个网站的风格做，但内容换成我的。”
- “把这些 Obsidian 笔记或 Word 草稿变成博客文章。”
- “帮我检查这个站能不能发布。”
- “把这个静态站部署到 GitHub Pages 或 Cloudflare Pages。”

所以这套 skill 把完整流程拆成一组小阶段。每个阶段都有输入、输出、边界和验收 gate。gate 不通过，就回到最小负责的 skill 去修，而不是整站重做。

## 流程总览

```mermaid
flowchart LR
    idea["想法 / 参考 / 草稿"]
    theme["寻找主题"]
    refs["寻找风格参考"]
    build["生成或复刻静态站"]
    personalize["替换个人内容"]
    posts["添加文章"]
    review{"验收 gate"}
    publish["发布或准备部署"]
    handoff["交付"]

    idea --> theme --> refs --> build --> personalize --> posts --> review
    build --> review
    personalize --> review
    posts --> review
    review -- 通过 --> publish --> handoff
    review -- 修复 --> build
```

## 参考过的热门 Skill 项目

这份 README 和整个 skill suite 的结构，参考了几个目前比较活跃的公开项目：

- [openai/skills](https://github.com/openai/skills)：强调标准、安装方式、目录式分发，README 很克制。
- [anthropics/skills](https://github.com/anthropics/skills)：每个 skill 独立成文件夹，用 `SKILL.md` frontmatter 和正文说明触发条件与执行方式。
- [togethercomputer/skills](https://github.com/togethercomputer/skills)：`SKILL.md` 保持精简，把细节拆到 `references/`、`scripts/`、`agents/openai.yaml`，更像产品级 skill 包。
- [claude-office-skills/skills](https://github.com/claude-office-skills/skills)：适合普通用户阅读，有清晰分类、直接使用方式和任务导向说明。
- [Gentleman-Programming/Gentleman-Skills](https://github.com/Gentleman-Programming/Gentleman-Skills)：skill inventory、触发场景、安装路径和社区贡献流程写得清楚。
- [kid-sid/codex-spellbook](https://github.com/kid-sid/codex-spellbook)：强调验证脚本、安装检查和工程化工具箱。
- [reachmeshailesh-boop/codex-skill-pack](https://github.com/reachmeshailesh-boop/codex-skill-pack)：README 精简，包含安装方式和示例 prompt。
- [Agent Skills specification](https://agentskills.io/)：提供通用的 `SKILL.md` 文件夹格式、渐进式加载、可选 scripts/references/assets，以及跨客户端复用思路。

我们吸收了这些做法：

- 根目录 README 先讲清楚项目价值和 skill 地图。
- `SKILL.md` 尽量精简，细节放到 `references/` 或脚本里。
- 每个 skill 都有 `agents/openai.yaml`，方便 UI 展示。
- 明确列出 skill inventory，让用户知道该用哪个。
- 用验证脚本和 fixtures 保证后续修改不会把核心规则弄坏。
- 把发布、隐私残留、路径兼容、源码可读性做成硬验收。

我们刻意不同的地方：

- 这不是通用 skill 市场，而是一套窄而完整的个人网站工作流。
- `review-static-site` 是硬 gate，不是最后可有可无的润色。
- 默认先做零依赖静态站，而不是先引入框架。
- 不只检查本地 HTTP，也要求尽量支持直接打开 `index.html`。

## Skill 地图

| Skill | 什么时候用 | 主要输出 |
|---|---|---|
| `from-idea-to-personal-site` | 用户想从想法、参考、材料一路做到可验证网站，甚至发布 | 完整 pipeline 路由和最终交付 |
| `search-blog-theme` | 需要寻找视觉方向、主题、风格参考或模板候选 | 3-5 个已验证方向和推荐方案 |
| `find-style-references` | 已经有大致方向，但建站前还需要真实网站/模板参考 | 4-8 个参考、浏览器观察和可实现设计 brief |
| `make-personal-site` | 想做原创的零依赖静态个人站 | HTML/CSS/JS 页面、资源和 `EDITING.md` |
| `copy-website-style` | 给了 URL、截图、模板或设计稿，希望复刻风格 | 静态风格复刻站，个人内容替换为占位或用户内容 |
| `personalize-site` | 生成站点还需要替换用户身份、简介、链接、项目、metadata | 属于用户自己的内容，并清理原站/demo 残留 |
| `add-blog-posts` | 要导入 Markdown、Obsidian、Word、旧 HTML、图片、数学公式、链接等文章内容 | 新增或更新文章页、索引、资源和编辑说明 |
| `edit-site-part` | 只想细改一个区域、组件、样式、文案或交互 | 小范围修改，并回到同一区域验证 |
| `review-static-site` | 交付或发布前要检查静态站质量 | 静态审计、浏览器检查、pass/fail 结果或修复 |
| `publish-static-site` | 要发布到 GitHub Pages、Cloudflare Pages、Netlify、Vercel | 部署设置、配置文件、手动步骤或线上 URL |
| `build-personal-site` | agent 内部需要判断下一步该用哪个子 skill | 路由决策和修复循环协调 |

## Skill 拓扑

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

## 常见 Pipeline

从想法到本地网站：

```text
from-idea-to-personal-site
  -> search-blog-theme，如果方向不清楚
  -> find-style-references
  -> make-personal-site
  -> personalize-site，如果用户给了个人材料
  -> review-static-site
```

从参考网站到个人站：

```text
from-idea-to-personal-site
  -> copy-website-style
  -> personalize-site
  -> add-blog-posts，如果用户给了文章
  -> review-static-site
```

从已选风格到原创站：

```text
find-style-references
  -> make-personal-site
  -> review-static-site
```

已有网站，新增文章：

```text
add-blog-posts
  -> review-static-site
```

发布前流程：

```text
review-static-site
  -> publish-static-site
```

![生成后的个人网站 mockup](assets/readme/site-preview-mockup.png)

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

生成出来的示例站点默认不要放进公开仓库，除非已经明确做过隐私审查。临时探索目录不是 skill API 的一部分。

## 安装

如果是项目内使用 Codex，可以把 skills 放在：

```text
<your-project>/.agents/skills/
```

如果希望用户级全局使用，可以把这些 skill 文件夹复制到你的 agent 客户端使用的 skills 目录。Codex 风格的目录通常是：

```text
~/.codex/skills/
```

或者：

```text
~/.agents/skills/
```

不同客户端的位置可能不一样。这套 skill 遵循通用 `SKILL.md` 文件夹格式，可以迁移到兼容 Agent Skills 的客户端。

## 示例 Prompt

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

## 质量 Gate

这套 skill 把验证当成产品的一部分，而不是最后的可选检查。

![静态站验收 gate 示意图](assets/readme/validation-gates.png)

主要 gate：

- 方向 gate：主题或参考足够具体，可以开始实现。
- 参考 gate：基于审美词的原创站，在建站前已经从多个搜索角度找参考，并尽可能检查至少 3 个强参考。
- 结构 gate：需要的页面类型存在；博客类站点必须有列表页和文章详情页。
- 内容 gate：用户提供的身份信息出现在正确位置；原站身份和 demo 残留被清掉。
- 路径 gate：站内路径默认使用页面相对路径，包括嵌套页面和 JS 动态生成链接。
- 编码 gate：源码是 UTF-8 可读的，不依赖浏览器自动修复乱码。
- 浏览器 gate：优先使用当前轮可调用工具列表里实际暴露的交互式浏览器工具。在 Codex 里，这可能是被路由进当前轮的 Browser/in-app browser 插件。没有可调用浏览器工具时，agent 不能假装已经做过浏览器验证；应该请用户启用/点名该工具，或者用 Playwright/截图/静态检查兜底并说明限制。
- 隐私 gate：发布目录里没有 `.env`、凭据、私钥、token、本机绝对路径或临时文件。
- 发布 gate：部署根目录明确，包含 `index.html`，并已通过 review 或明确接受风险。

## 验证

验证 skill suite 本身：

```text
python scripts/validate_skill_suite.py --strict
```

验证静态站检查脚本的正向样例：

```text
python .agents/skills/review-static-site/scripts/static_site_check.py tests/fixtures/valid-static-site
```

反向 fixtures：

```text
python .agents/skills/review-static-site/scripts/static_site_check.py tests/fixtures/root-absolute-broken-site
python .agents/skills/review-static-site/scripts/static_site_check.py tests/fixtures/privacy-leak-site
```

这两个反向样例应该失败。它们用来保证根路径错误和隐私泄露问题一直能被检查出来。

## 发布理念

发布被刻意放在 gate 后面：

- 除非用户明确接受风险，否则发布前必须经过 `review-static-site`。
- 不用部署去掩盖本地路径问题。
- 未经用户明确授权，不 push、不建仓库、不建项目、不上传文件、不绑定域名、不改 DNS。
- 当前版本优先简单静态托管。
- 如果用户没有偏好，纯静态个人站优先考虑 Cloudflare Pages 或 GitHub Pages。

## 设计原则

- 从用户目标出发，而不是从框架出发。
- 默认输出纯静态网站。
- 个人网站首屏应该有用，不要做成营销 landing page。
- 复刻参考站时，默认替换原站个人身份内容。
- 用户没提供个人事实时，用可编辑占位，不编造。
- 每个 skill 足够窄，方便测试和修复。
- 能确定性检查的部分尽量写成脚本。

## License

公开分发前建议补一个明确的 License。
