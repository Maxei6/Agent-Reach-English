# -*- coding: utf-8 -*-
"""Web — any URL via Jina Reader. Always available."""

import re
import urllib.request

from agent_reach.utils.url import host_matches, normalize_public_http_url

from .base import Channel

_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
_MAX_RESPONSE_BYTES = 5 * 1024 * 1024
_ANTIBOT_SCAN_BYTES = 4096
_JINA_TARGET_STATUS_RE = re.compile(r"^Warning: Target URL returned error (\d{3})\b", re.M)
_REDDIT_BLOCK_RE = re.compile(
    r"(?:#{1,6}\s*)?(?:"
    r"you['’]ve been blocked by network security\.\s+"
    r"to continue,\s+log in to your reddit account or use your developer token\b"
    r"|whoa there, pardner!\s+your request has been blocked due to a network policy\.)",
    re.IGNORECASE,
)


def _is_antibot_page(body: bytes) -> bool:
    """Recognize high-confidence Jina/Cloudflare challenge responses."""
    sample = body[:_ANTIBOT_SCAN_BYTES].decode("utf-8", errors="ignore").casefold()

    jina_captcha_warning = "warning:" in sample and "requiring captcha" in sample
    challenge_structure = any(
        marker in sample
        for marker in (
            "title: just a moment...",
            "## performing security verification",
            "title: attention required! | cloudflare",
        )
    )
    cloudflare_block = "title: attention required! | cloudflare" in sample and (
        "ray id" in sample or "/cdn-cgi/challenge-platform/" in sample
    )
    return (jina_captcha_warning and challenge_structure) or cloudflare_block


class WebChannel(Channel):
    name = "web"
    description = "Any web page"
    backends = ["Jina Reader"]
    tier = 0

    def can_handle(self, url: str) -> bool:
        return True  # Fallback — handles any URL

    def check(self, config=None):
        # Always-available fallback: no local command and no network probe; keep Doctor overhead at zero
        self.active_backend = self.backends[0]
        return "ok", "Read any web page through Jina Reader (curl https://r.jina.ai/URL)"

    def read(self, url: str) -> str:
        """Read a web page through Jina Reader and return Markdown."""
        url = normalize_public_http_url(url)
        jina_url = f"https://r.jina.ai/{url}"
        req = urllib.request.Request(
            jina_url,
            headers={"User-Agent": _UA, "Accept": "text/plain"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read(_MAX_RESPONSE_BYTES + 1)
        if len(body) > _MAX_RESPONSE_BYTES:
            raise ValueError(
                f"Jina Reader response exceeds {_MAX_RESPONSE_BYTES} byte limit"
            )
        if _is_antibot_page(body):
            raise RuntimeError(
                "Jina Reader returned an anti-bot/interstitial page instead of the target content; "
                "use a site-specific tool or browser instead"
            )
        text = body.decode("utf-8")
        header, separator, content = text.partition("Markdown Content:")
        if separator:
            status = _JINA_TARGET_STATUS_RE.search(header)
            if status and status.group(1) in ("404", "410"):
                raise RuntimeError(f"Target page returned HTTP {status.group(1)}")
        else:
            content = text
        if host_matches(url, "reddit.com", "redd.it") and _REDDIT_BLOCK_RE.match(
            content.lstrip()
        ):
            raise RuntimeError("Reddit returned a network block page instead of the requested content")
        return text
