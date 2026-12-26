# How results are judged

- **Hit:** the note beats the account's median for the same metric at a similar
  age. The median is fixed when the prediction is recorded, from up to 30 recent
  notes, with at least 10.
- **Similar age:** numbers read 6 to 14 days after publishing (`7d`), or after 30
  days (`30d`) when there is no `7d` baseline yet. The first reading in the
  window counts. One export a week catches every note in its `7d` window.
- **Matching:** exports hold no note id, so a note is matched by its title and by
  a publication time within 48 hours of the one the user gave.
- **When a rule is judged:** only at 8, 16, and 24 results. Checking after every
  note would sooner or later make luck look like a pattern.
- **Supported:** this many hits would happen by chance at most 5% of the time at
  that check. Across all three checks, a useless rule passes about 7% of the time.
- **Retired:** clearly worse than usual, or no clear effect after 24 results.
- **Growing accounts:** they beat their old median with any note. When there are
  at least 8 notes without the rule in the same period, their hit rate becomes
  the bar if it is above 50%.
- **After approval** the count starts again, so a supported rule can still fail.

This is not a controlled experiment. Topic, timing, and luck all matter.
