"""Đếm số cách ghép thẻ quà tặng để thanh toán trên ví MoMo."""

from functools import lru_cache


def clean_values(values):
    """Lọc, sắp xếp rồi bỏ các mệnh giá trùng bên cạnh nhau. O(n log n) thời gian, O(n) bộ nhớ."""
    valid_values = sorted(value for value in values if type(value) is int and value > 0)
    result = []
    for value in valid_values:
        if not result or value != result[-1]:
            result.append(value)
    return result


def count_pay_ways_v1(amount, values):
    """Thử từng số lượng thẻ và nhớ kết quả. O(k*A²) thời gian, O(k*A) bộ nhớ cho phần đếm."""
    if amount < 0:
        return 0
    coins = clean_values(values)

    @lru_cache(maxsize=None)
    def count(index, remaining):
        """Đếm số cách với các mệnh giá từ index trở đi, sâu tối đa k + 1 tầng."""
        if remaining == 0:
            return 1
        if index == len(coins):
            return 0
        ways = 0
        for rest in range(remaining, -1, -coins[index]):
            ways += count(index + 1, rest)
        return ways

    return count(0, amount)


def count_pay_ways_v2(amount, values):
    """Điền bảng một chiều theo từng mệnh giá. O(k*A) thời gian, O(A) bộ nhớ cho phần đếm."""
    if amount < 0:
        return 0
    ways = [0] * (amount + 1)
    ways[0] = 1
    for coin in clean_values(values):
        for total in range(coin, amount + 1):
            ways[total] += ways[total - coin]
    return ways[amount]


def pay_ways_message(amount, values):
    """Dùng bảng một chiều để tạo thông báo. O(n log n + k*A) thời gian, O(n + A) bộ nhớ."""
    if amount <= 0:
        return "Số tiền không hợp lệ."
    coins = clean_values(values)
    ways = count_pay_ways_v2(amount, coins)
    if ways == 0:
        return f"Không ghép được {amount} nghìn đồng từ các thẻ hiện có."
    coin_list = ", ".join(str(coin) for coin in coins)
    return f"Có {ways} cách ghép {amount} nghìn đồng từ các thẻ {coin_list}."


if __name__ == "__main__":
    print(pay_ways_message(100, [10, 20, 50]))
    print(pay_ways_message(100, [50, 20, 10, 20]))
    print(pay_ways_message(35, [10, 20]))
    print(pay_ways_message(60, [0, -10, 20, 30]))
    print(pay_ways_message(0, [10, 20]))
    print(pay_ways_message(1000, [1, 2, 5, 10, 20, 50]))
