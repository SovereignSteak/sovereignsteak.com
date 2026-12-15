# SovereignSteak monorepo

Source for [sovereignsteak.com](https://sovereignsteak.com), its small projects, and published research.

## Layout

```text
apps/site/          sovereignsteak.com Cloudflare Worker and static assets
apps/calc/          calc.sovereignsteak.com RPN calculator Worker
research/koblitz-generators/   SECG Koblitz generator-selection study
research/max-k-cut/           Finite cut gadgets at four colors and beyond
research/max-5-cut/           Sharp 33/34 bound for five-color cut gadgets
```

Browser-only projects that are part of the main site live under
`apps/site/public/projects/`. Independently deployed applications live under `apps/`.
Research packages, including their reproducibility data, live under `research/`.
The [Max-k-Cut report](research/max-k-cut/) includes the results through Round 04,
proof notes and offline verification instructions. The [original five-color
certificate](research/max-5-cut/) remains available separately.

## Common commands

```sh
npm run dev                 # main site
npm run check               # main site, calculator, and research tests
npm run deploy              # main site
npm run deploy:calc         # calculator subdomain
npm run test:research       # Python exact-arithmetic tests
```

Each deployed application retains its own package file, lockfile, and Wrangler
configuration so it can also be developed independently.

## Secrets

No production secret belongs in this repository. Worker secrets are stored in
Cloudflare, and future CI credentials belong in GitHub Actions secrets. Local values
belong in ignored `.dev.vars` or `.env` files; commit only sanitized `.example` files.

## License

This repository is released under the [Zero-Clause BSD license](LICENSE). Code,
documentation, and research materials may be used, modified, and redistributed
without an attribution requirement, to the extent they are subject to copyright.
Third-party material retains its own license, including [Ziang Ni’s MIT notice](research/max-k-cut/NI_MIT_LICENSE.txt).
