"""Coin change two ways: the fewest coins for an amount, and how many ways there are to make it."""


def fewest_coins(coins, amount):
    """Returns (count, coins_used), or (-1, []) when the amount can't be made."""
    INF = amount + 1
    best = [0] + [INF] * amount
    last = [0] * (amount + 1)
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x and best[x - c] + 1 < best[x]:
                best[x], last[x] = best[x - c] + 1, c
    if best[amount] == INF:
        return -1, []
    used, x = [], amount
    while x:
        used.append(last[x])
        x -= last[x]
    return best[amount], sorted(used)


def ways(coins, amount):
    """Order doesn't matter: 1+2 and 2+1 are the same way. Coins on the outside loop is what makes that true."""
    count = [1] + [0] * amount
    for c in coins:
        for x in range(c, amount + 1):
            count[x] += count[x - c]
    return count[amount]


def greedy_coins(coins, amount):
    """Largest coin first. Right for 1, 2, 5, 10, ... but not for every set, which is the point of the tests."""
    used = []
    for c in sorted(coins, reverse=True):
        while amount >= c:
            used.append(c)
            amount -= c
    return (len(used), sorted(used)) if amount == 0 else (-1, [])
