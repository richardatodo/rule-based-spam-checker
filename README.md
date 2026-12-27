# Rule-Based Spam Checker

A small, explainable Python program that classifies labelled SMS messages as `spam` or `ham` using hand-written rules. It uses only the Python standard library; it does not use machine learning or third-party packages.

## Project files

- `spam_checker.py` — reads the dataset, applies the rules, and prints an evaluation report.
- `messages.txt` — 30 labelled SMS examples: 15 `spam` and 15 `ham`.

## Data source and attribution

The messages are a balanced sample selected from the **SMS Spam Collection** dataset by Tiago Almeida and José María Gómez Hidalgo, distributed through the UCI Machine Learning Repository:

- Dataset page: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Dataset DOI: https://doi.org/10.24432/C5CC84
- License: **CC BY 4.0** — https://creativecommons.org/licenses/by/4.0/

The original collection contains 5,574 labelled messages. This project includes 15 ham and 15 spam messages selected across the respective label groups to create a small balanced test sample. The labels and message text are retained from the source dataset.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run

Open a terminal in the repository folder and run:

```bash
python spam_checker.py
```

## Hand-written rules

The program adds points when a message matches these signals. A score of **3 or more** is classified as spam; otherwise it is classified as ham.

1. **Prize and reward wording (+2):** looks for terms such as `winner`, `won`, `prize`, `reward`, and `bonus`.
2. **Urgency (+1):** looks for pressure phrases such as `urgent`, `final warning`, and `limited offer`.
3. **Action prompts (+1):** looks for phrases such as `claim`, `apply now`, `register today`, and `verify your`.
4. **Financial lures (+2):** looks for phrases such as `guaranteed loan`, `double your money`, and `bank details`.
5. **Links (+2):** detects `http://`, `https://`, or `www.` links.
6. **Phone/short-code calls to action (+1):** detects long digit sequences and prompts such as `text YES to 80000`.
7. **Shouting/repeated punctuation (+1):** detects all-uppercase messages or repeated exclamation marks.

These are simple clues, not proof that a message is spam. Legitimate messages can contain some of the same words, and spam messages can avoid them.

## Actual test run

The following results were printed by running `python spam_checker.py` against the 30 rows in `messages.txt`:

```text
RULE-BASED SPAM CHECKER RESULTS
==================================
Correct guesses: 18 out of 30
Accuracy: 60.0%
False alarms (ham guessed as spam): 0
Misses (spam guessed as ham): 12
Wrong guesses: 12
```

The program also prints each of the 12 misclassified messages, its true label, and its predicted label. The error counts reconcile: **18 correct + 0 false alarms + 12 misses = 30 messages**.

## What the rules get wrong

The current rules produce false negatives (spam classified as ham). Two recurring types are:

1. **Premium-rate or paid text-message promotions.** Example: `Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121 to receive entry question(std txt rate)T&C's apply 08452810075over18's`. This is labelled spam in the source dataset, but the rules do not recognize the abbreviated wording (`wkly`, `tkts`), the short-code payment instruction, or the premium-rate number format. The message therefore does not collect enough points.
2. **Commercial subscription or mobile-content offers.** Example: `Update_Now - Xmas Offer! Latest Motorola, SonyEricsson & Nokia & FREE Bluetooth! Double Mins & 1000 Txt on Orange. Call MobileUpd8 on 08000839402 or call2optout/F4Q=`. This is labelled spam, but the rules do not include product promotions, free mobile content, or the offer-specific vocabulary used here. The phone number is embedded in a longer string, so the simple number pattern does not match it.

Other missed examples show the same limitation: the hand-written vocabulary is narrow and does not cover the many abbreviations, premium-rate billing patterns, and mobile marketing phrases found in this dataset.

## Limitations

This is a small, balanced sample of 30 messages, not the full UCI collection. The 60.0% accuracy describes only this sample and should not be treated as evidence of real-world spam-filter performance. The rules were written by hand and have not been tuned to the dataset. A production spam filter would need broader patterns, a larger evaluation set, and careful monitoring of both false alarms and misses.
