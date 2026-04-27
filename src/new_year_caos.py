import pytest


def minimumBribes(q):
    raise NotImplementedError("Implement minimumBribes")


class TestMinimumBribes:
    @pytest.mark.parametrize(
        ("queue", "expected"),
        [
            ([1, 2, 3, 4, 5], 0),
            ([2, 1, 5, 3, 4], 3),
            ([1, 2, 5, 3, 7, 8, 6, 4], 7),
        ],
    )
    def test_returns_total_bribes_for_valid_queues(self, queue, expected):
        assert minimumBribes(queue) == expected

    def test_marks_queue_as_too_chaotic(self):
        queue = [2, 5, 1, 3, 4]

        try:
            result = minimumBribes(queue)
            assert result == "Too chaotic"
        except ValueError as error:
            assert "chaotic" in str(error).lower()
