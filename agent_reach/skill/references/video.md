# Video

This edition supports YouTube.

## YouTube subtitles

```bash
# Inspect available languages before choosing one track.
yt-dlp --no-playlist --list-subs "URL"

# Example: download English subtitles for only the linked video.
yt-dlp --no-playlist --write-sub --write-auto-sub --sub-langs en --skip-download -o "/tmp/%(id)s" "URL"
```

Prefer a human-written subtitle track when available, otherwise captions in
the spoken language. Choose an exact available language code (such as
`en-orig`) instead of downloading every translated track. Machine-translated
captions may be rate-limited; use them only when needed.

When subtitles are unavailable and a configured transcription provider exists,
follow the Agent Reach/Doctor guidance for audio transcription.

## Search / metadata

Use the retained YouTube route selected by the environment. Verify the video
ID/title before summarizing when similarly named videos exist.

Do not download large media files unless the task actually requires it.
