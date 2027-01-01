"""Regression coverage for applicable December upstream fixes."""

import os
import stat
from unittest.mock import MagicMock, patch

import pytest

from agent_reach.channels.web import WebChannel
from agent_reach.config import Config
from agent_reach.utils.paths import atomic_write_private_text, make_private_dir


def _read(url, text):
    response = MagicMock()
    response.__enter__.return_value.read.return_value = text.encode("utf-8")
    with patch("urllib.request.urlopen", return_value=response):
        return WebChannel().read(url)


@pytest.mark.parametrize("code", [404, 410])
def test_jina_target_missing(code):
    body = f"Title: Missing\nWarning: Target URL returned error {code}: Gone\nMarkdown Content:\nFallback"
    with pytest.raises(RuntimeError, match=f"HTTP {code}"):
        _read("https://example.com/missing", body)


def test_jina_warning_inside_content_is_not_metadata():
    body = "Title: Example\nMarkdown Content:\nWarning: Target URL returned error 404: Not Found"
    assert _read("https://example.com/article", body) == body


@pytest.mark.parametrize("block", [
    "You've been blocked by network security. To continue, log in to your Reddit account or use your developer token.",
    "## Whoa there, pardner! Your request has been blocked due to a network policy.",
])
def test_reddit_block_pages_are_not_success(block):
    body = "Title: Reddit\nMarkdown Content:\n" + block
    with pytest.raises(RuntimeError, match="network block page"):
        _read("https://www.reddit.com/r/example", body)
    assert _read("https://example.com/article", body) == body


def test_reddit_post_quoting_block_is_not_rejected():
    body = "Title: Reddit\nMarkdown Content:\nMy post quotes: Whoa there, pardner! Your request has been blocked due to a network policy."
    assert _read("https://www.reddit.com/r/example", body) == body


@pytest.mark.skipif(os.name == "nt", reason="POSIX permissions")
def test_private_writes_skip_redundant_chmod(tmp_path, monkeypatch):
    directory = tmp_path / "private"
    directory.mkdir(mode=0o700)

    def refused(*args, **kwargs):
        raise PermissionError("chmod denied")

    monkeypatch.setattr(os, "fchmod", refused)
    monkeypatch.setattr(os, "chmod", refused)
    Config(directory / "config.yaml").set("key", "value")
    atomic_write_private_text(directory / "secret.txt", "secret")
    assert Config(directory / "config.yaml").get("key") == "value"
    assert stat.S_IMODE((directory / "config.yaml").stat().st_mode) == 0o600
    assert stat.S_IMODE((directory / "secret.txt").stat().st_mode) == 0o600


@pytest.mark.skipif(os.name == "nt", reason="POSIX permissions")
def test_insecure_directory_still_fails_closed(tmp_path, monkeypatch):
    directory = tmp_path / "public"
    directory.mkdir()
    directory.chmod(0o755)

    def refused(*args, **kwargs):
        raise PermissionError("chmod denied")

    monkeypatch.setattr(os, "fchmod", refused)
    with pytest.raises(PermissionError, match="chmod denied"):
        make_private_dir(directory)
