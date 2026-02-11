from dataclasses import dataclass
from datetime import timedelta


@dataclass
class SubtitleSegment:
    index: int
    start_seconds: float
    end_seconds: float
    text: str

    def to_srt_block(self) -> str:
        return (
            f"{self.index}\n"
            f"{format_srt_time(self.start_seconds)} --> {format_srt_time(self.end_seconds)}\n"
            f"{self.text.strip()}\n"
        )


def format_srt_time(total_seconds: float) -> str:
    if total_seconds < 0:
        total_seconds = 0

    td = timedelta(seconds=total_seconds)
    total_ms = int(td.total_seconds() * 1000)
    hours = total_ms // 3_600_000
    minutes = (total_ms % 3_600_000) // 60_000
    seconds = (total_ms % 60_000) // 1_000
    milliseconds = total_ms % 1_000

    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"


class SubtitleWriter:
    def __init__(self) -> None:
        self._segments: list[SubtitleSegment] = []

    def add_segment(self, start_seconds: float, end_seconds: float, text: str) -> SubtitleSegment:
        segment = SubtitleSegment(
            index=len(self._segments) + 1,
            start_seconds=start_seconds,
            end_seconds=end_seconds,
            text=text,
        )
        self._segments.append(segment)
        return segment

    def to_srt(self) -> str:
        blocks = [segment.to_srt_block() for segment in self._segments]
        return "\n".join(blocks).strip() + "\n" if blocks else ""
