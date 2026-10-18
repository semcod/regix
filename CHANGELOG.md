# Changelog

## [Unreleased]

### Added
- Per-file incremental cache for `regix gates` (`--cache`/`--no-cache`, default
  on): each file's analysis is keyed by its content hash + the active backend
  versions, independent of git ref/commit. The existing commit-sha-keyed
  snapshot cache in `regix/cache.py` only helps a *fixed* ref (a tag or
  already-analyzed commit) — it's unusable for `ref=local` (never gets a
  `commit_sha`) and gets fully invalidated by every new commit on a moving
  ref like `HEAD`, even when only one file actually changed. This is exactly
  the cost paid on every koru loop iteration and every manual gate check
  (~60-90s on semcod/koru). Implemented via `regix.cache.split_cached_files`/
  `update_file_cache` (a gzipped JSON index keyed by relative path) and wired
  into `snapshot.capture(use_file_cache=True)`, which only runs backends on
  files whose hash or backend-versions fingerprint changed, then merges in
  cached symbols for everything else.
  Verified: 26 new cache-layer tests + 2 new `capture()` integration tests
  (mock backend call counts prove unchanged files are skipped and only the
  actually-changed file gets re-analyzed) plus a real timing run against this
  repo — identical gate results both times, second run ~2x faster with zero
  disk reads (`0inputs` vs `2368inputs` per `/usr/bin/time`). Full test suite
  (354 tests) passes.
- `GateCheck` now carries `file`/`symbol` so gate violations can be attributed
  to a specific location in output.

## [0.1.34] - 2026-10-18

### Docs
- Update README.md

### Other
- Update uv.lock

## [0.1.33] - 2026-07-06

### Docs
- Update README.md

### Test
- Update tests/test_cli.py
- Update tests/test_radon_mi_granularity.py

### Other
- Update regix/backends/radon_backend.py
- Update regix/cli.py
- Update regix/config.py

## [0.1.32] - 2026-07-05

### Docs
- Update CHANGELOG.md
- Update README.md

### Test
- Update tests/test_cache.py
- Update tests/test_cli.py
- Update tests/test_snapshot.py

### Other
- Update VERSION
- Update local.dev.txt
- Update regix/__init__.py
- Update regix/cache.py
- Update regix/cli.py
- Update regix/gates.py
- Update regix/models.py
- Update regix/snapshot.py
- Update uv.lock

## [0.1.30] - 2026-06-29

### Docs
- Update README.md

## [0.1.29] - 2026-05-31

### Docs
- Update README.md

### Other
- Update VERSION
- Update regix/__init__.py
- Update uv.lock

## [0.1.27] - 2026-05-31

### Docs
- Update README.md

### Test
- Update tests/test_integrations.py

### Other
- Update regix/integrations/__init__.py

## [0.1.26] - 2026-05-27

### Docs
- Update README.md
- Update SUMD.md

### Test
- Update tests/test_smells.py

### Other
- Update Taskfile.yml
- Update regix/smells.py
- Update sumd.json

## [0.1.25] - 2026-05-27

### Docs
- Update README.md
- Update SUMD.md
- Update project/README.md
- Update project/context.md

### Test
- Update tests/test_cli.py
- Update tests/test_git.py
- Update tests/test_impact.py
- Update tests/test_smells.py

### Other
- Update .code2llm_cache/Taskfile_1779900343305000000_11833.pkl
- Update .code2llm_cache/__init___1779897835519850039_3516.pkl
- Update .code2llm_cache/architecture_backend_1779908930768000000_6443.pkl
- Update .code2llm_cache/cli_1779897644973144597_16374.pkl
- Update .code2llm_cache/cli_1779909017065000000_20518.pkl
- Update .code2llm_cache/config_1779897397247131857_17077.pkl
- Update .code2llm_cache/config_1779908889928000000_17516.pkl
- Update .code2llm_cache/git_1779897531094775179_6594.pkl
- Update .code2llm_cache/git_1779900255809000000_7252.pkl
- Update .code2llm_cache/impact_1779897417207313405_11925.pkl
- ... and 28 more files

## [0.1.24] - 2026-05-27

### Docs
- Update README.md

### Test
- Update tests/test_git.py
- Update tests/test_models.py

### Other
- Update regix/models.py

## [0.1.23] - 2026-05-27

### Docs
- Update README.md

### Other
- Update regix/cli.py
- Update regix/git.py
- Update regix/models.py

## [0.1.22] - 2026-05-27

### Docs
- Update README.md
- Update project/README.md
- Update project/context.md

### Other
- Update .code2llm_cache/cli_1779896484248062833_16027.pkl
- Update .code2llm_cache/code2llm_backend_1779895967831000000_10086.pkl
- Update .code2llm_cache/compare_1779895984053000000_7953.pkl
- Update .code2llm_cache/impact_1779895977074000000_11668.pkl
- Update .code2llm_cache/models_1779895979625000000_13153.pkl
- Update .code2llm_cache/snapshot_1779895982038000000_8273.pkl
- Update project/analysis.toon.yaml
- Update project/calls.mmd
- Update project/calls.png
- Update project/calls.toon.yaml
- ... and 15 more files

## [0.1.21] - 2026-05-27

### Docs
- Update README.md
- Update TODO.md
- Update project/README.md
- Update project/context.md

### Other
- Update project/analysis.toon.yaml
- Update project/calls.mmd
- Update project/calls.png
- Update project/calls.toon.yaml
- Update project/calls.yaml
- Update project/compact_flow.mmd
- Update project/compact_flow.png
- Update project/duplication.toon.yaml
- Update project/evolution.toon.yaml
- Update project/flow.mmd
- ... and 13 more files

## [0.1.20] - 2026-05-27

### Docs
- Update README.md

### Other
- Update regix/integrations/planfile.py

## [0.1.19] - 2026-05-27

### Docs
- Update README.md

### Other
- Update regix/cli.py
- Update regix/impact.py
- Update regix/integrations/planfile.py
- Update regix/snapshot.py
- Update uv.lock

## [0.1.18] - 2026-05-19

### Docs
- Update README.md

### Test
- Update tests/conftest.py
- Update tests/test_integrations.py

### Other
- Update regix/backends/architecture_backend.py
- Update regix/backends/base.py
- Update regix/backends/docstring_backend.py
- Update regix/backends/structure_backend.py
- Update uv.lock

## [0.1.17] - 2026-05-19

### Docs
- Update README.md

### Other
- Update uv.lock

## [0.1.16] - 2026-05-19

### Docs
- Update README.md

### Test
- Update tests/test_benchmark.py
- Update tests/test_integrations.py

### Other
- Update regix/benchmark/probes.py
- Update regix/integrations/__init__.py
- Update uv.lock

## [0.1.15] - 2026-05-19

### Docs
- Update README.md

### Test
- Update tests/test_benchmark.py

### Other
- Update uv.lock

## [0.1.14] - 2026-05-19

### Docs
- Update README.md

### Test
- Update tests/test_benchmark.py
- Update tests/test_cli.py
- Update tests/test_config.py
- Update tests/test_config_full.py
- Update tests/test_snapshot.py

### Other
- Update regix.yaml
- Update regix/__main__.py
- Update regix/backends/architecture_backend.py
- Update regix/benchmark.py.bak
- Update regix/benchmark/cli.py
- Update regix/benchmark/factory.py
- Update regix/benchmark/models.py
- Update regix/benchmark/probes.py
- Update regix/benchmark/reporter.py
- Update regix/compare.py
- ... and 4 more files

## [0.1.13] - 2026-05-19

### Docs
- Update README.md
- Update project/README.md
- Update project/context.md

### Other
- Update project.sh
- Update project/analysis.toon.yaml
- Update project/calls.mmd
- Update project/calls.png
- Update project/calls.toon.yaml
- Update project/calls.yaml
- Update project/compact_flow.mmd
- Update project/compact_flow.png
- Update project/duplication.toon.yaml
- Update project/evolution.toon.yaml
- ... and 32 more files


## [Unreleased]

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

### Fixed
- Fix string-concat issues (ticket-06d47ed2)
- Fix unused-imports issues (ticket-4fb302bf)
- Fix string-concat issues (ticket-fc0ad061)
- Fix unused-imports issues (ticket-1fee0f0c)
- Fix wildcard-imports issues (ticket-94255818)
- Fix ai-boilerplate issues (ticket-b9f41270)
- Fix ai-boilerplate issues (ticket-16a8fa4b)

### Fixed
- Fix string-concat issues (ticket-57e00386)
- Fix unused-imports issues (ticket-61231e5d)
- Fix duplicate-imports issues (ticket-b6ae509a)
- Fix magic-numbers issues (ticket-e44c3780)
- Fix ai-boilerplate issues (ticket-053eeda2)

### Fixed
- Fix unused-imports issues (ticket-0bde17f3)
- Fix string-concat issues (ticket-6db3468c)
- Fix unused-imports issues (ticket-e5c3279d)
- Fix unused-imports issues (ticket-c101a5d4)
- Fix duplicate-imports issues (ticket-5b111a30)
- Fix magic-numbers issues (ticket-3e9e5089)
- Fix unused-imports issues (ticket-d2062800)
- Fix unused-imports issues (ticket-69e5d148)
- Fix duplicate-imports issues (ticket-17e7ab71)
- Fix unused-imports issues (ticket-cc15ce69)
- Fix duplicate-imports issues (ticket-8628573d)
- Fix string-concat issues (ticket-258ef67d)
- Fix unused-imports issues (ticket-c4827859)
- Fix unused-imports issues (ticket-7368f1b0)
- Fix string-concat issues (ticket-6382eedf)
- Fix unused-imports issues (ticket-c22fdecd)
- Fix smart-return-type issues (ticket-4fc3119c)
- Fix unused-imports issues (ticket-32e4b358)
- Fix duplicate-imports issues (ticket-c940fe15)
- Fix magic-numbers issues (ticket-ef8db94a)
- Fix ai-boilerplate issues (ticket-030c3bda)
- Fix unused-imports issues (ticket-9727732c)
- Fix unused-imports issues (ticket-92d71d68)
- Fix unused-imports issues (ticket-82568973)
- Fix duplicate-imports issues (ticket-1630346c)
- Fix magic-numbers issues (ticket-582e504d)
- Fix string-concat issues (ticket-2e46383f)
- Fix unused-imports issues (ticket-3a01a30a)
- Fix magic-numbers issues (ticket-f8ad41ba)
- Fix unused-imports issues (ticket-9f496964)
- Fix unused-imports issues (ticket-c416f3b1)
- Fix unused-imports issues (ticket-816aeaae)
- Fix string-concat issues (ticket-5bbc452f)
- Fix unused-imports issues (ticket-958ddbeb)
- Fix string-concat issues (ticket-de373714)
- Fix unused-imports issues (ticket-fe79d7ce)
- Fix string-concat issues (ticket-20155b8a)
- Fix unused-imports issues (ticket-2054d593)
- Fix unused-imports issues (ticket-3dc7c36c)
- Fix smart-return-type issues (ticket-89e7133c)
- Fix ai-boilerplate issues (ticket-576e3028)

### Added
- Added `tox.ini` for multi-Python testing (py39-py313, lint, type)
- Added `bump_version` stage to `pyqual.yaml` for automatic version increment before publish
- Added Development section to README.md documenting tox and pyqual pipeline

### Changed
- Updated `pyqual.yaml` publish stage to use pre-bumped version from VERSION file

### Docs
- Update CHANGELOG.md
- Update README.md
- Update TODO.md

### Test
- Update tests/conftest.py
- Update tests/test_backends.py
- Update tests/test_benchmark.py
- Update tests/test_code2llm_backend.py
- Update tests/test_config.py
- Update tests/test_config_full.py
- Update tests/test_exceptions.py
- Update tests/test_gates.py
- Update tests/test_history.py
- Update tests/test_integrations.py
- ... and 2 more files

### Other
- Update planfile.yaml
- Update regix/backends/__init__.py
- Update regix/backends/code2llm_backend.py
- Update regix/benchmark.py
- Update regix/cli.py
- Update regix/config.py
- Update regix/models.py
- Update regix/smells.py

### Docs
- Update CHANGELOG.md
- Update README.md
- Update TODO.md
- Update project/README.md
- Update project/context.md

### Test
- Update tests/test_backends.py

### Other
- Update planfile.yaml
- Update project.sh
- Update project/analysis.toon.yaml
- Update project/calls.mmd
- Update project/compact_flow.mmd
- Update project/evolution.toon.yaml
- Update project/flow.mmd
- Update project/index.html
- Update project/map.toon.yaml
- Update project/project.toon.yaml
- ... and 18 more files

### Test
- Update tests/conftest.py

### Docs
- Update BENCHMARK.md
- Update README.md

### Other
- Update Makefile
- Update project.sh
- Update pyqual.yaml
- Update regix/__init__.py
- Update regix/backends/__init__.py
- Update regix/backends/architecture_backend.py
- Update regix/backends/coverage_backend.py
- Update regix/backends/docstring_backend.py
- Update regix/backends/lizard_backend.py
- Update regix/backends/radon_backend.py
- ... and 5 more files

### Docs
- Update CHANGELOG.md
- Update README.md
- Update TODO.md
- Update docs/README.md
- Update docs/architecture.md
- Update docs/configuration.md
- Update project/README.md
- Update project/context.md

### Test
- Update tests/test_smells.py

### Other
- Update planfile.yaml
- Update project/analysis.toon.yaml
- Update project/calls.mmd
- Update project/calls.png
- Update project/compact_flow.mmd
- Update project/compact_flow.png
- Update project/duplication.toon.yaml
- Update project/evolution.toon.yaml
- Update project/flow.mmd
- Update project/flow.png
- ... and 15 more files

### Other
- Update regix/compare.py

### Docs
- Update README.md
- Update docs/README.md
- Update docs/algitex.md
- Update docs/code2docs.md
- Update docs/code2llm.md
- Update docs/costs.md
- Update docs/devloop.md
- Update docs/ecosystem.md
- Update docs/llx.md
- Update docs/planfile.md
- ... and 4 more files

### Docs
- Update README.md
- Update TODO.md
- Update docs/api.md
- Update docs/architecture.md
- Update docs/configuration.md
- Update docs/index.md
- Update project/README.md
- Update project/context.md

### Test
- Update tests/__init__.py
- Update tests/test_backends.py
- Update tests/test_compare.py
- Update tests/test_config.py
- Update tests/test_models.py
- Update tests/test_regix.py
- Update tests/test_report.py

### Other
- Update .gitignore
- Update LICENSE
- Update planfile.yaml
- Update prefact.yaml
- Update project/analysis.toon.yaml
- Update project/calls.mmd
- Update project/calls.png
- Update project/compact_flow.mmd
- Update project/compact_flow.png
- Update project/duplication.toon.yaml
- ... and 28 more files

- refactor(tests): CLI interface improvements
- refactor: extract config from_dict into section parsers (CC 44→8), fix cache lookup bug
- feat(build): add configuration management system
- docs: update TODO.md with full audit results
- docs: add docstrings to VallmBackend and other backend classes
- chore: add tox.ini for multi-python testing
- chore: add bump_version stage before publish
- fix: add JSON coverage report to pytest addopts for pyqual
- chore: bump version to 0.1.11 [skip ci]
- chore: pyqual auto-fix iterations (multiple commits)

