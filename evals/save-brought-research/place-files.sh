#!/usr/bin/env bash
set -eu
rm -rf wiki notes
mkdir -p wiki notes
cd wiki
git init -q -b master .
git config user.name "Nick P"; git config user.email "nick@example.com"
cat > Home.md <<'MD'
A wiki of research on AI: tools, models, agents and methods.

## Topics

*No topics yet. Start one from the [Topic template](Template-Topic).*

## How it's organised

- **Topic pages** are curated by people and kept current.
- **Reports** are single research results, dated and never edited after they are published.
MD
printf '**[Home](Home)**\n' > _Sidebar.md
git add -A; git commit -qm "Initial Home page"
cd ..
cat > notes/vector-db-research.md <<'MD'
# Vector databases for small teams

## Summary of options

Quiverdb is an embedded vector store that runs inside the app process, so there is no server to run ([Quiverdb docs](https://quiverdb.example/docs)). Lanternstore is a hosted service with a free tier of one million vectors ([Lanternstore pricing](https://lanternstore.example/pricing)).

## Recommendation

For a team under five people with fewer than a few million vectors, an embedded store is usually enough. A benchmark from last year found query times under 20 ms at one million vectors for both (https://benchmarks.example/vectors-2025).

Lanternstore's pricing page also lists a paid tier ([Lanternstore pricing](https://lanternstore.example/pricing)).
MD
