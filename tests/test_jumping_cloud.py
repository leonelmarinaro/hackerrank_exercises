# 7
# 0 0 1 0 0 1 0

# 6
# 0 0 0 0 1 0

from src.jumping_cloud import jumpingOnClouds


class TestJumpingCloud:
    def test_happy_1(self):
        assert jumpingOnClouds([0, 0, 1, 0, 0, 1, 0]) == 4

    def test_happy_2(self):
        assert jumpingOnClouds([0, 0, 0, 0, 1, 0]) == 3
