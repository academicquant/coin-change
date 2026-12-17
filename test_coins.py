import functools
import random
import unittest

from coins import fewest_coins, ways, greedy_coins


def slow_multisets(coins, amount):
    coins = sorted(set(coins))
    out = []

    def go(i, left, picked):
        if left == 0:
            out.append(picked)
            return
        if i == len(coins):
            return
        k = 0
        while k * coins[i] <= left:
            go(i + 1, left - k * coins[i], picked + [coins[i]] * k)
            k += 1
    go(0, amount, [])
    return out


class CoinTests(unittest.TestCase):
    def test_known_answers(self):
        self.assertEqual(fewest_coins([1, 2, 5], 11), (3, [1, 5, 5]))
        self.assertEqual(fewest_coins([2], 3), (-1, []))
        self.assertEqual(fewest_coins([1], 0), (0, []))
        self.assertEqual(ways([1, 2, 5], 5), 4)
        self.assertEqual(ways([2], 3), 0)
        self.assertEqual(ways([10], 10), 1)

    def test_greedy_can_be_wrong(self):
        self.assertEqual(greedy_coins([1, 3, 4], 6), (3, [1, 1, 4]))
        self.assertEqual(fewest_coins([1, 3, 4], 6), (2, [3, 3]))

    def test_against_listing_every_way(self):
        rng = random.Random(5)
        for _ in range(1500):
            coins = rng.sample(range(1, 13), rng.randint(1, 4))
            amount = rng.randint(0, 30)
            every = slow_multisets(coins, amount)
            self.assertEqual(ways(coins, amount), len(every))
            n, used = fewest_coins(coins, amount)
            if every:
                self.assertEqual(n, min(map(len, every)))
                self.assertEqual(sum(used), amount)
                self.assertTrue(all(c in coins for c in used))
            else:
                self.assertEqual((n, used), (-1, []))

    def test_uk_coins(self):
        uk = [1, 2, 5, 10, 20, 50, 100, 200]
        self.assertEqual(ways(uk, 200), 73682)
        for amount in range(0, 400):
            self.assertEqual(fewest_coins(uk, amount)[0], greedy_coins(uk, amount)[0])


if __name__ == "__main__":
    unittest.main()
