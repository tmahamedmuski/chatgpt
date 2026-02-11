import argparse
import time
from pathlib import Path

import speech_recognition as sr
from deep_translator import GoogleTranslator

from subtitle_writer import SubtitleWriter


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Live voice translation with subtitle output",
    )
    parser.add_argument("--source", default="en", help="Source language code")
    parser.add_argument("--target", default="es", help="Target language code")
    parser.add_argument(
        "--phrase-time-limit",
        type=int,
        default=4,
        help="Seconds for each listening chunk",
    )
    parser.add_argument(
        "--output",
        default="",
        help="Optional SRT output path",
    )
    return parser.parse_args()


def run_live_translation(source_lang: str, target_lang: str, phrase_time_limit: int, output_path: str) -> None:
    recognizer = sr.Recognizer()
    translator = GoogleTranslator(source=source_lang, target=target_lang)
    writer = SubtitleWriter()

    print("Starting live translation...")
    print(f"Source language: {source_lang} | Target language: {target_lang}")
    print("Press Ctrl+C to stop.\n")

    start_time = time.monotonic()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            while True:
                print("Listening...")
                audio = recognizer.listen(source, phrase_time_limit=phrase_time_limit)
                chunk_start = time.monotonic() - start_time

                try:
                    original_text = recognizer.recognize_google(audio, language=source_lang)
                except sr.UnknownValueError:
                    print("Could not understand speech in this chunk.")
                    continue
                except sr.RequestError as exc:
                    print(f"Speech recognition error: {exc}")
                    continue

                try:
                    translated_text = translator.translate(original_text)
                except Exception as exc:  # external service failures
                    print(f"Translation error: {exc}")
                    continue

                chunk_end = time.monotonic() - start_time
                segment = writer.add_segment(chunk_start, chunk_end, translated_text)

                print(f"[{segment.index}] {translated_text}")

                if output_path:
                    Path(output_path).write_text(writer.to_srt(), encoding="utf-8")

        except KeyboardInterrupt:
            print("\nStopping translation...")
            if output_path:
                Path(output_path).write_text(writer.to_srt(), encoding="utf-8")
                print(f"Subtitle file saved to: {output_path}")


def main() -> None:
    args = parse_args()
    run_live_translation(
        source_lang=args.source,
        target_lang=args.target,
        phrase_time_limit=args.phrase_time_limit,
        output_path=args.output,
    )


if __name__ == "__main__":
    main()
