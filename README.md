# Live Voice Translation Subtitles

A starter automation project for translating spoken language in real time and outputting live subtitles.

## Problem this project solves
When one person speaks a language that others do not understand, this tool:
1. Captures speech from the microphone.
2. Converts speech to text.
3. Translates text to a target language.
4. Prints live translated subtitles and optionally saves them to an `.srt` subtitle file.

## Features
- Real-time microphone listening.
- Speech-to-text with Google Speech Recognition backend.
- Translation using `deep-translator` (Google Translate provider).
- Rolling subtitle output in terminal.
- `.srt` file generation for later playback.

## Project structure
- `src/live_voice_subtitles.py` - main real-time pipeline.
- `src/subtitle_writer.py` - subtitle segment writer.
- `tests/test_subtitle_writer.py` - unit tests for subtitle formatting and timing.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/live_voice_subtitles.py --source en --target es --output subtitles.srt
```

## CLI options
- `--source` source language code (default: `en`)
- `--target` target language code (default: `es`)
- `--phrase-time-limit` chunk duration in seconds per recognition cycle (default: `4`)
- `--output` optional `.srt` output path

Example:
```bash
python src/live_voice_subtitles.py --source hi --target en --phrase-time-limit 5 --output meeting.srt
```

## Notes
- Requires internet for speech recognition and translation providers.
- Microphone permissions may be needed on your OS.
- This is a starter project and can be extended with:
  - speaker diarization
  - confidence scores
  - websocket streaming to a web UI
  - multi-language subtitle tracks
