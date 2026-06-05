# GitHub Pages

Official docs:

- Publishing source: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- Custom workflows: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

Use GitHub Pages when the user wants GitHub-native hosting.

## Choose Branch Source Or Actions

Use branch source when:

- The deploy root is repository root.
- Or the deploy root is `/docs`.
- The site needs no custom build process.

Use GitHub Actions when:

- The deploy root is `site/`, `dist/`, `out/`, or another custom folder.
- The repository contains source files outside the deploy root.
- The user wants to avoid moving generated files into root or `/docs`.
- Symbolic links or custom publishing behavior are involved.

## Branch Source

Dashboard steps:

1. Push the deploy files to GitHub.
2. On GitHub, open the repository.
3. Go to `Settings`.
4. In the sidebar, open `Pages`.
5. Under `Build and deployment`, set `Source` to `Deploy from a branch`.
6. Select branch, usually `main`.
7. Select folder: `/ (root)` or `/docs`.
8. Save.
9. Wait for the Pages deployment.
10. Verify the generated URL.

Use `.nojekyll` when:

- The site has folders beginning with `_`.
- The site should be served exactly as static files without Jekyll processing.
- Assets unexpectedly disappear under GitHub Pages.

## GitHub Actions

Dashboard steps:

1. On GitHub, open the repository.
2. Go to `Settings` -> `Pages`.
3. Under `Build and deployment`, set `Source` to `GitHub Actions`.
4. Add `.github/workflows/pages.yml`.
5. Set `path` in `actions/upload-pages-artifact` to the deploy root.
6. Push the workflow and static output.
7. Watch the `Actions` tab for the deploy run.
8. Verify the Pages URL.

Workflow for a no-build static folder:

```yaml
name: Deploy static site to GitHub Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v4
        with:
          path: site
      - id: deployment
        uses: actions/deploy-pages@v4
```

Replace `path: site` with the actual deploy root.

## Path Warnings

- Project site URL: `https://OWNER.github.io/REPOSITORY/`.
- User or organization site URL: `https://OWNER.github.io/`.
- Root-absolute asset links may fail on project sites.
- A `CNAME` file does not by itself configure a custom domain in repository settings; the domain must also be configured in GitHub Pages settings.

Common failures:

- `404`: Pages not enabled, wrong source folder, wrong artifact path, or not enough time for deployment.
- Unstyled page: root-absolute asset paths broken under a project subpath.
- Workflow failed: missing Pages permissions, wrong artifact folder, or `index.html` missing from uploaded artifact.
- Custom domain not working: DNS and GitHub Pages settings are not both configured.
