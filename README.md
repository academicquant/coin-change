# Coin change in Python: fewest coins and number of ways

There are two coin change questions and I think they look so alike that people probably mix them up in interviews more than anything else in this chapter (I've seen it happen quite a lot). The first one asks for the fewest coins that make an amount and the second asks how many different ways there are to make it. They use nearly the same loop, although the order of the two loops matters for the second one and it's very easy to get it backwards.

```python
from coins import fewest_coins, ways, greedy_coins

fewest_coins([1, 2, 5], 11)     # (3, [1, 5, 5])
fewest_coins([2], 3)            # (-1, []) can't be done
ways([1, 2, 5], 5)              # 4
greedy_coins([1, 3, 4], 6)      # (3, [1, 1, 4]), but fewest_coins gives (2, [3, 3])
```

## The loop order

For `ways` the coins go on the outside and the amounts go on the inside, so each coin gets added once all the ones before it are done and 1 + 2 and 2 + 1 are only counted once. If you swap the loops round you'll be counting ordered sequences instead, which is really a different question and it has a bigger answer. For `fewest_coins` the order of the loops doesn't matter. I've also kept the last coin used at each amount, so that you can get the coins themselves back as well as how many of them there are.

I've put the greedy version in to show why you'd need the table at all. Taking the biggest coin each time works fine for pounds and pence, but if your coins are 1, 3 and 4 it makes 6 with three coins when two 3s would have done it.

## Tests

You can run them with `python3 -m unittest test_coins` and you'll only need the standard library. The main test makes 1,500 random sets of coins and amounts, and checks both the count and the fewest coins against a slow version that lists every single way there is (it's slow, but I don't think it can be wrong). I also checked UK coins, where you should get 73,682 ways to make £2, and for every amount below £4 the greedy answer and the table agree, which is what you'd expect for pounds and pence.

## More practice

If you'd like to practise them, I've worked through both questions (in six languages) at https://academicquant.co.uk/coding-coin-change?utm_source=github&utm_medium=post&utm_campaign=github-coin-change and https://academicquant.co.uk/coding-coin-change-ways?utm_source=github&utm_medium=post&utm_campaign=github-coin-change

MIT licence.
