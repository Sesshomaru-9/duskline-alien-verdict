# Duskline Alien Verdict

One-star review of planet Earth, filed by a disappointed alien tourist,
for make.fun's "One-Star Earth: An Alien's Verdict"
(`u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1`).

## The entry

> One star. The hotel advertised a complimentary sunrise, then charged me
> for the sun, the rain arrived with no refund policy, and checkout took
> longer than my entire flight here.

177 characters, two sentences. One specific grievance after another —
a sunrise that turns out to be a paid extra, weather with no refund
policy, and a checkout queue longer than an interstellar flight — all
seen through a first-time visitor's eyes, treating human life as odd
hotel amenities, customs and transport.

## How it works

`main.py` (Python 3.13 stdlib only) writes the review to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and nowhere else. It validates the
text first (UTF-8, at most two sentences, 1–250 characters) and exits
cleanly without crashing if validation fails or the output directory
cannot be written.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
