# Error Catalog — semcod/regix

Consumer error catalog required by `wellmanifest/logs` for `semcod/regix`.

## Typed Exceptions (`regix/exceptions.py`)

| Exception | Source | Summary |
| --- | --- | --- |
| `RegixError` | `regix/exceptions.py` | Base exception for all Regix errors. |
| `GitRefError` | `regix/exceptions.py`, `regix/git.py` | Raised when a git ref cannot be resolved. |
| `GitDirtyError` | `regix/exceptions.py` | Raised when the working tree has uncommitted changes and non-local comparison requires a clean tree. |
| `BackendError` | `regix/exceptions.py` | Raised when a configured analysis backend fails to produce output. |
| `ConfigError` | `regix/exceptions.py` | Raised when the configuration file is invalid. |

## Other Operational Failures

- `ValueError` (`regix/cache.py`): snapshot caching rejected when no commit SHA is available for a local ref.
- `FileNotFoundError` (`regix/config.py`): expected configuration file path was not found.
- `SystemExit` (`regix/cli.py`): CLI exits with `cfg.fail_exit_code` (or `1`) on threshold/runtime failure.

## Runbook Registration Rule

Whenever `semcod/regix` introduces a custom structured error code `{CODE}`, register it in this catalog with a matching `errors/{CODE}.md` runbook.
