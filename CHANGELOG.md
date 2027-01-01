# Changelog

All notable changes to the English / International Edition are documented here.

## Unreleased

### 2027-01-01 — selective upstream maintenance

- Keep private file writes working in sandboxes that refuse redundant chmod calls, while still failing if insecure modes cannot be tightened (#884).
- Reject Jina target HTTP 404/410 and Reddit network-block responses rather than reporting successful reads (#1026, #965).
- Document single-video subtitle retrieval and explicit track selection (#942, #958); audio transcription already disables playlists.
- Remove two stray non-English punctuation marks from diagnostics.
- Reviewed upstream through `6b0b283e`; retain the existing 1.5 CLI and international channel scope. Do not import the 1.6 runtime, cloud upsells or unrelated channel changes.

### 2026-12-01 — selective upstream maintenance

- Reject falsy non-mapping YAML configurations and non-string keys before they can be mistaken for empty settings.
- Hide Windows consoles for noninteractive Doctor probes and transcription subprocesses without detaching them.
- Respect explicitly configured CA trust stores in yt-dlp audio downloads while preserving certificate verification.
- Restore the protected Ubuntu CI check names while keeping the additional macOS matrix job.
- Prefer an already-mounted Agent Reach MCP for supported read/search actions when it covers the correct session.
- Adapted upstream PRs #745, #898, #849 and #1021; reviewed changes through `8d9ecc1f` without importing the incompatible 1.6 browser runtime or excluded channels.

### 2026-11-01 — selective upstream maintenance

- Raised the tested yt-dlp baseline to upstream's 2026.8.19 release and kept the official `[default]` dependency set.
- Added macOS CI coverage and a mypy gate, matching useful upstream release hardening without importing the incompatible 1.6 runtime.
- Removed two stray CJK punctuation marks from retained Reddit agent-facing guidance.
- Ported upstream's Windows retry for atomically replacing private files; applied it to both text state and YAML config writes.
- Forwarded OS-detected proxies to pipx, uv and npm package installer subprocesses without replacing explicitly configured proxy values.
- Added cross-platform regression tests for transient Windows file locks and proxy handling.
- Kept the established English/international 1.5 CLI and channel scope; upstream's incompatible 1.6 runtime/browser overhaul is not copied wholesale.

### Fork scope

- Converted the primary README and agent-facing project guidance to English.
- Added a clear explanation of why this fork exists.
- Retained the `agent-reach` package and CLI names for drop-in compatibility.
- Changed repository-facing URLs to `Maxei6/Agent-Reach-English`.
- Removed China-specific integrations from the maintained international edition.
- Refreshed installation and migration instructions so an agent can replace the upstream package while preserving local configuration.

## Upstream history

This repository is derived from https://github.com/Panniantong/Agent-Reach.

For historical changes made before this fork diverged, consult the upstream project's changelog and Git history.

## License

MIT. The upstream copyright and license notice are preserved in `LICENSE`.
