# Netlify

Official docs:

- Create deploys: https://docs.netlify.com/deploy/create-deploys/
- Build configuration: https://docs.netlify.com/build/configure-builds/overview/

Use Netlify when the user wants simple static hosting, deploy previews, or dashboard-first setup.

## Git Integration

Dashboard steps:

1. Open Netlify.
2. Choose `Add new project`.
3. Import from GitHub, GitLab, Bitbucket, or Azure DevOps.
4. Select the repository.
5. Fill build settings:
   - Base directory: leave blank for a normal repo root.
   - Build command: leave blank for a pure static site with no build step.
   - Publish directory: the deploy root, for example `site`.
6. Deploy.
7. Verify the generated Netlify URL.

Use a `netlify.toml` when the repo should carry deployment settings in Git:

```toml
[build]
  publish = "site"
```

If a build command exists:

```toml
[build]
  command = "npm run build"
  publish = "dist"
```

Setting meanings:

- Base directory: where Netlify runs the build command; blank means repository root.
- Build command: command that creates deploy-ready files; blank is fine for pure static output.
- Publish directory: folder Netlify actually deploys; only files inside this folder go live.

Common failures:

- Published blank or old page: publish directory points to the wrong folder.
- Assets missing: assets live outside the publish directory.
- Build fails even though no build is needed: remove unnecessary build command.
- Monorepo confusion: set base directory and publish directory relative to that base.
