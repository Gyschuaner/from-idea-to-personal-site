# Path Strategy

Generated plain static sites should work in three common contexts:

- Directly opening `index.html` from the filesystem for a quick manual preview.
- Serving the folder over local HTTP for browser automation and console/network checks.
- Deploying to a static host that may serve the site from a domain root or a subpath.

Default rule:

- Use page-relative paths for site-local links and assets.
- From root pages, use `assets/style.css`, `assets/script.js`, `posts/example.html`, and `about.html`.
- From nested pages, use `../assets/style.css`, `../index.html`, `../blog.html`, and sibling-relative links as appropriate.
- Do not use `/assets/style.css`, `/posts/example.html`, `/data/posts.json`, `/images/foo.png`, or `/` for internal navigation by default.

Also check JavaScript-generated links, search results, tag filters, copy buttons, dynamic cards, RSS/sitemap references, image covers, CSS `url(...)` values, favicons, fonts, and KaTeX/math vendor assets.

Root-absolute paths are acceptable only when all of these are true:

- The user explicitly wants server-root-only deployment.
- The chosen host serves the site at the domain root or the framework is configured with the correct base path.
- The user accepts that direct double-click opening and GitHub project Pages subpaths may not work.

Do not "fix" root-absolute path problems by deploying to a server that happens to make them work. Fix the generated source paths unless the user explicitly chooses server-root-only behavior.
