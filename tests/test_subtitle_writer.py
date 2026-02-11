import unittest

from src.subtitle_writer import SubtitleWriter, format_srt_time


class SubtitleWriterTests(unittest.TestCase):
    def test_format_srt_time(self) -> None:
        self.assertEqual(format_srt_time(0), "00:00:00,000")
        self.assertEqual(format_srt_time(65.789), "00:01:05,789")

    def test_writer_generates_incrementing_segments(self) -> None:
        writer = SubtitleWriter()
        segment1 = writer.add_segment(0.2, 2.4, "Hola mundo")
        segment2 = writer.add_segment(2.5, 5.1, "Como estas")

        self.assertEqual(segment1.index, 1)
        self.assertEqual(segment2.index, 2)

    def test_to_srt_output(self) -> None:
        writer = SubtitleWriter()
        writer.add_segment(0.0, 1.0, "Line one")
        writer.add_segment(1.0, 2.5, "Line two")

        expected = (
            "1\n"
            "00:00:00,000 --> 00:00:01,000\n"
            "Line one\n\n"
            "2\n"
            "00:00:01,000 --> 00:00:02,500\n"
            "Line two\n"
        )
        self.assertEqual(writer.to_srt(), expected)


if __name__ == "__main__":
    unittest.main()
