# Source map · fjell-cache 0.1.0a1

Inspect `fjell_cache`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Cache`](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/src/fjell_cache/__init__.py#L15) · declaration
- [`CachedStore`](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/src/fjell_cache/__init__.py#L65) · declaration

Choose Cache for a reader and CachedStore when writes must invalidate observations. Exercise the finally path for an ambiguous write, then require a fresh underlying read. Use a separate instance for each authorization scope.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_expiry_and_lru`](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/tests/test_contract.py#L32)
- [`test_write_through`](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/tests/test_contract.py#L54)
- [`test_invalidate_during_load_prevents_stale_fill`](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/tests/test_contract.py#L69)
- [`test_mismatched_reader`](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/tests/test_contract.py#L85)

The [reference file](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/tests/test_contract.py) comes from `e71cf8525f33515cd9d2fef7864176678455f733`. Its SHA-256 is `819b1793e1adcb4570faf4b9d4fc3e9ee13260b98efeb4dec1c87f6de9de8b35`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Warm the cache as A, start another read, then remove access before it returns and request the same address as B. The old value must not appear. Also force a failed load followed by a clean retry.

[Run the source checks](verify.md) · [Plan an integration](use.md)
