# Fjell cache for Python

**Source preview · Python 3.11+ · Apache-2.0**

A scoped read-through cache with bounded capacity, expiry and write invalidation.

Keep an instance per principal and projection. A cache miss asks its backing reader
for the complete typed key. Hits update recency without extending the original lifetime.
A writable backing store can receive guarded mutations. The cache invalidates the key
even when a write reports an uncertain outcome. Independent writes, related summaries
and query results need explicit invalidation. A cache hit is never proof of persistence.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Use `Cache(reader, ttl=30, capacity=128)` for reads or `CachedStore(store)` to forward mutations.
Call `invalidate(key)` for a single record and `invalidate()` for the whole scope.

## Component boundary

- Python distribution `fjell-cache` exposes `fjell_cache`. See the [implementation](src/fjell_cache/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core)
- The [component guide](https://getfjell.com/cache.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-cache)
