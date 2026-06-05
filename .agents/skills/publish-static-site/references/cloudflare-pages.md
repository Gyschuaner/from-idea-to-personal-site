# Cloudflare Pages

Official docs:

- Static HTML: https://developers.cloudflare.com/pages/framework-guides/deploy-anything/
- Git integration: https://developers.cloudflare.com/pages/get-started/git-integration/
- Direct Upload: https://developers.cloudflare.com/pages/get-started/direct-upload/

Use Cloudflare Pages as the default for generated plain static sites.

## Dashboard Entry

Cloudflare dashboard labels change. Prefer the visible Pages path over memorized button names:

- If the dashboard shows `Workers & Pages` -> `Ship something new`, do not assume the old `Create application` flow is visible.
- If the page shows `Looking to deploy Pages? Get started` at the bottom, click that `Get started` link for Cloudflare Pages.
- On the Pages `Get started` screen, choose either `Import an existing Git repository` or `Drag and drop your files`.
- The top-level `Upload your static files` option may look similar, but verify whether it creates a Pages project or a Workers/static-assets project. For this skill, the intended product is Cloudflare Pages unless the user explicitly asked for Workers.

## Git Integration

Best for ongoing personal sites and blogs.

Required information:

- Git provider and repository.
- Production branch, usually `main`.
- Deploy root, such as `site`.
- Whether there is a build step. For pure static output, there is no build step.

Dashboard steps:

1. Open Cloudflare dashboard.
2. Go to `Workers & Pages`.
3. If the screen says `Ship something new`, click the bottom link `Looking to deploy Pages? Get started`.
4. On the Pages `Get started` screen, choose `Import an existing Git repository` -> `Get started`.
5. If the older dashboard is shown instead, choose `Create application` -> `Pages` -> `Import an existing Git repository`.
6. Select or connect the Git provider, usually `Continue with GitHub`.
7. Select the repository.
8. Fill the build settings:
   - Project name: a short site name.
   - Production branch: `main`, unless the repo uses another branch.
   - Framework preset: none, static HTML, or the closest "no framework" option.
   - Build command: `exit 0` for plain static output with no build step.
   - Build output directory: the deploy root, for example `site`.
9. Start the first deployment.
10. Use the generated `*.pages.dev` URL for verification.

If `index.html` is at repository root, set the output directory to the root value accepted by the dashboard, commonly `/` or `.`. Prefer moving generated output into a clear folder such as `site/` only if that matches the repo's existing pattern.

Common failures:

- `404` at the `*.pages.dev` root: wrong build output directory or missing top-level `index.html`.
- CSS missing: output directory excludes assets or the site uses a broken root path.
- Old page still visible: deployment did not run from the branch the user changed.
- Functions expected but missing: plain static deployment does not need Pages Functions.

## Direct Upload

Use only for quick manual publishing or local one-off output.

Dashboard drag-and-drop steps:

1. Open Cloudflare dashboard.
2. Go to `Workers & Pages`.
3. If the screen says `Ship something new`, click the bottom link `Looking to deploy Pages? Get started`.
4. On the Pages `Get started` screen, choose `Drag and drop your files` -> `Get started`.
5. If the older dashboard is shown instead, choose `Create application` -> `Pages` -> `Direct Upload` or the drag-and-drop option.
6. On `Deploy a site by uploading your project`, enter a project name.
7. Click `Create project`.
8. Upload the deploy root folder, or upload a zip whose contents include `index.html` at the top level.
9. Click `Deploy site`.
10. Verify the generated `*.pages.dev` URL.

Upload packaging rule:

- If uploading a folder, select the deploy root itself.
- If uploading a zip, zip the contents of the deploy root, not a parent directory that contains the deploy root as a nested folder.
- After upload, the deployed file tree must have `index.html` at the deployment root.

Wrangler steps, only when CLI use is appropriate:

```text
npx wrangler pages project create
npx wrangler pages deploy <DEPLOY_ROOT>
```

Important Direct Upload warning:

- A Direct Upload project cannot later switch to Git integration. If the user wants automatic deploys later, create a new Git-integrated project instead.
