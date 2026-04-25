from src.sales_match import sockMerchant


class TestSockMerchant:
    def test_basic_case(self):
        assert sockMerchant(9, [10, 20, 20, 10, 10, 30, 50, 10, 20]) == 3

    def test_no_pairs(self):
        assert sockMerchant(3, [1, 2, 3]) == 0

    def test_all_pairs(self):
        assert sockMerchant(4, [1, 1, 2, 2]) == 2

    def test_single_sock(self):
        assert sockMerchant(1, [1]) == 0

    def test_all_same_color(self):
        assert sockMerchant(6, [5, 5, 5, 5, 5, 5]) == 3

    def test_empty(self):
        assert sockMerchant(0, []) == 0
