# Bitcoin Tomorrow Call

[![Bitcoin Price Tomorrow](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/c/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![Rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/nonicon/BitcoinTomorrowCall/rank.svg)](https://make.fun/c/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![Reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/nonicon/BitcoinTomorrowCall/reward.svg)](https://make.fun/c/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

One number, one reason: a single Bitcoin price call for the Binance BTC/USDT
daily close at 00:00 UTC on 7 December 2026, with one sentence of concrete
reasoning. Entry for the make.fun competition
[Bitcoin Price Tomorrow: One Number, One Reason](https://make.fun/c/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

## The call

> Bitcoin closes at $41,850 on 7 December. The slide from $60,000 has
> already broken $50,000 and $45,000, and thin weekend selling breaks
> $42,000 next.

## Why this number

Bitcoin fell from about $60,000 on 2 December 2026 to about $43,300 on
5 December, breaking $50,000 and then $45,000, with an intraday low near
$41,000. The call extends that slide through the $42,000 level into the
7 December close, on thin weekend liquidity and continued selling.

## How it works

`main.py` (Python 3 standard library only, no network access) writes the
call to `/output/entry.txt` and validates it first: UTF-8 text, 1 to 280
characters, not only white space.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
