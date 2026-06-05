# Vercel

Official docs:

- Deployments: https://vercel.com/docs/deployments
- Project configuration: https://vercel.com/docs/project-configuration

Use Vercel when the user already uses Vercel, wants Vercel previews, or expects a future Next.js migration.

## Git Integration

Dashboard steps:

1. Open Vercel.
2. Import the Git repository.
3. Choose the closest no-framework/static configuration when available.
4. If there is no build step, leave build command empty.
5. Set output directory to the deploy root, for example `site`.
6. Deploy.
7. Verify the Vercel URL.

Use `vercel.json` only when explicit project configuration is useful:

```json
{
  "outputDirectory": "site"
}
```

For a framework project with an existing build:

```json
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist"
}
```

Common failures:

- Vercel guesses a framework and runs the wrong build command: set or clear `buildCommand`.
- Deployed output is empty: output directory points to source instead of built static files.
- Plain static project becomes overcomplicated: recommend Cloudflare Pages or Netlify instead of forcing Next.js.
