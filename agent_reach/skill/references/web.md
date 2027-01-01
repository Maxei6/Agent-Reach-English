# Web pages and RSS

## Normal web pages

Use Jina Reader for readable Markdown:

```bash
curl -s "https://r.jina.ai/URL"
```

If Jina returns an anti-bot/interstitial page instead of the target content,
use a site-specific retained tool or a user-controlled browser path rather than
pretending the page was read successfully. Check Jina's response metadata
for target HTTP 404/410 and do not summarize a missing page as valid content.
Treat a Reddit network block page as a failed read; ask the user to open the
page in their own browser rather than retrying the blocked route.

## RSS / Atom

Use Python `feedparser` or the existing Agent Reach RSS channel.

Check availability:

```bash
agent-reach doctor --json
```

Preserve feed titles, item URLs, publication dates, and ordering when those
fields are available.
