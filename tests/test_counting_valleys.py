from src.counting_valleys import countingValleys


class TestCountingValleys:
    def test_counting_valleys(self):
        assert countingValleys(8, "UDDDUDUU") == 1
