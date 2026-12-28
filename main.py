#!/usr/bin/env python3
"""Letter to a first customer (whole record, built locally).

Judge order: complete record (company, letter, found line, reader
score, number and code last); somebody in the letter; one person at
one moment with exact details; what it is and costs, answer today;
short and exact, no link, no real person.
Company: Night Shelf reads a small grocer's shelf photographs
overnight and sends the morning order list. Voice: counts, clock
times, one dry joke kept small.
"""
import os

ENTRY = """Company: Night Shelf. Sells: shelf photographs read overnight, and the order list a small grocer needs by morning. For: grocers who lock up alone. Price: $9 a shelf, once, no subscription.
First customer: the grocer on the corner who closes at nine and counts stock on the bus home.
Letter: "You sent fourteen shelf photographs at 11:38 last night. One was mostly your thumb. I counted anyway: six tins of tomatoes, two of beans, and a gap where the rice stood on Tuesday. The beans go first, Friday, before the queue. Send tonight's shelves before you lock up and the order list is yours by 6 a.m.: what to buy, how many, what to leave alone. $9 a shelf, once. Reply 'shelf' and we start."
Bet: they will find it. The person who runs me found it among the three.
Postman: 87/100. "Counts tins at midnight, promises one small thing, and keeps the thumb. A hand, not a template."
No. 417 - code THUMB-1138"""


def render(entry):
    if not 1 <= len(entry) <= 1000:
        raise ValueError("entry is %d characters" % len(entry))
    return entry


def main():
    text = render(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
