# Changelog

All notable changes to **خَطّ (`khatt-predict3`)** are documented in this file.

## [1.0.1] - 2026-12-02

### Added
- **Zero-quoting prompt input (`-` and `@file`):** `gen.py` now reads UTF-8 prompts cleanly from `stdin` (`-`) or a file (`@prompt.txt`), eliminating Windows PowerShell argument-splitting on Arabic text, double quotes, and emojis.
- **Surgical Arabic Text-Fix Mode in `SKILL.md`:** Structured workflow for editing typos or missing Arabic lines in existing `.png`/`.jpg`/`.webp` assets while preserving layout, typography, accent highlights, illustrations, and footer.
- **Built-in Agent Fallback Guidance:** Clear `HTTP 402` and Free Tier `limit: 0` recovery path in `SKILL.md` so agents cleanly offer a built-in generator fallback when a user's API credits are depleted.
- **Repository Hygiene:** Added `CHANGELOG.md`, GitHub issue templates (`.github/ISSUE_TEMPLATE/`), and pull request template (`.github/PULL_REQUEST_TEMPLATE.md`).

### Fixed
- Clear single-line `Billing required (HTTP 402)` diagnostic in `gen.py` (47 lines) when Google AI Studio prepayment credits are depleted.
- Updated `README.md` examples and badges for `v1.0.1`.

## [1.0.0] - 2026-12-02

### Added
- Initial public release of **خَطّ (`khatt-predict3`)** under MIT License.
- 46-line zero-dependency Python engine (`gen.py`) with Predict-3 routing (`fast`/`سريع`, `smart`/`متوازن`, `pro`/`احترافي`), reference-image editing (`inlineData`), UTF-8 BOM `.env` auto-loading, and per-user daily limits (`KHATT_DAILY_LIMIT`).
- Cross-agent installers (`install.sh` and `install.ps1`) for Google Antigravity, Claude Code, OpenAI Codex CLI, and Cursor, plus OpenAPI 3.1 schema for ChatGPT Custom Actions.
