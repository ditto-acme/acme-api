# acme-api

Orders API for the fictional Acme Corp. FastAPI on Cloudflare Python Workers.

This is a **demo app** for [Ditto](https://github.com/anikeshk/ditto), which checks whether what's live matches `main`. It pins old `fastapi` / `starlette` versions on purpose so there are known vulnerabilities to find.

- Live: https://acme-api.ditto-acme.workers.dev/api/orders
- Deploys are manual (Actions → **Deploy**). Merging to `main` does not ship.
- Each deploy tags the Worker version with the commit SHA (`pywrangler deploy --tag $GITHUB_SHA`).
