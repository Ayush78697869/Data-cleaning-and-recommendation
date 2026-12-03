# Data cleaning and recommendations in pure Python

A small social network pipeline written with only the standard library. It cleans raw JSON, suggests people you may know from friends of friends, and suggests pages with collaborative filtering.

| Step | Script | Reads | Result |
|---|---|---|---|
| 1. Clean | `cleaning.py` | `data.json` | `data1.json`, with 3 of 5 users and 4 of 5 pages kept |
| 2. People you may know | `recommendation.py` | `data1.json`, `data2.json` | Friends of friends, most mutual friends first |
| 3. Pages you might like | `pages_you_may_like.py` | `data2.json` | Pages liked by users with shared interests |

## 1. Clean the data

`cleaning.py` applies four rules to `data.json` and writes `data1.json`.

| Rule | What it removed here |
|---|---|
| Remove users with a missing name | User 3, whose name is blank |
| Remove inactive users, with no friends and no liked pages | User 5 |
| Remove duplicate friend entries | Sara listed Priya twice |
| Remove duplicate pages by id | The second page with id 104 |

```text
$ python cleaning.py
before: 5 users, 5 pages
after:  3 users, 4 pages, saved to data1.json
```

## 2. People you may know

If A knows B and B knows C, there is a good chance A knows C. `recommendation.py` goes through every friend of a user, collects their friends, drops the people the user already knows, and ranks the rest by the number of mutual friends.

```text
$ python recommendation.py
People Amit may know: [4] ['Sara']
People Amit may know: [7, 8, 9, 10, 11, 12] ['Kunal', 'Anjali', 'Ravi', 'Sneha', 'Arjun', 'Meera']
```

The first line uses the cleaned sample, where Amit knows Priya and Priya knows Sara. The second line uses the network of 30 users in `data2.json`. Kunal and Anjali come first because each shares two friends with Amit. The other four share one.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/friends_dark.png">
    <img alt="Friend graph for Amit in data2.json. His friends are Priya, Rahul, Sara, Neha and Vikram. Their friends are the suggestions: Kunal and Anjali with 2 mutual friends each, then Ravi, Sneha, Arjun and Meera with 1 each." src="assets/friends_light.png" width="830">
  </picture>
</p>

## 3. Pages you might like

Users engage with pages, and here a like is the interaction that counts. If two users like the same page, they probably share interests, so the other pages each one likes are worth suggesting to the other. This is a basic form of collaborative filtering:

> If two people like the same thing, maybe they will like other things each one likes too.

For example, Amit likes Python Developers (101) and Data Science Enthusiasts (102). Priya likes Data Science Enthusiasts (102) and AI & ML Community (103). Both like page 102, so page 103 is suggested to Amit and page 101 to Priya.

`pages_you_may_like.py` does this in three steps:

1. Map every user to the pages they like.
2. For each other user who shares at least one page, collect the pages the first user has not liked yet.
3. Score each page by the number of shared likes behind it and sort.

```text
$ python pages_you_may_like.py
Pages You Might Like for User 1: [103, 105, 107]
['AI & ML Community', 'Blockchain Innovators', 'Cloud Computing Pros']
```

Two users who share a page with Amit also like page 103, so it scores 2 and comes first. Pages 105 and 107 score 1 each. Users with nothing in common with Amit add no suggestions.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/pages_dark.png">
    <img alt="Amit likes Python Developers and Data Science Enthusiasts. Kunal and Rahul also like the first, Priya and Neha the second. Their other pages are the suggestions: AI &amp; ML Community with a score of 2, Cloud Computing Pros and Blockchain Innovators with 1 each." src="assets/pages_light.png" width="830">
  </picture>
</p>

## Run it

Python 3 is enough. There is nothing to install.

```bash
python cleaning.py
python recommendation.py
python pages_you_may_like.py
```

## Files

| File | What it is |
|---|---|
| `data.json` | Raw sample: 5 users and 5 pages, with a blank name, an inactive user, a repeated friend and a repeated page id |
| `data1.json` | The same sample after cleaning |
| `data2.json` | A larger network of 30 users and 27 pages for the recommendations |
| `assets/` | Diagrams of the two recommendation outputs above |

## Limits

* The sample files are small and written by hand, so the output shows the logic and says nothing about speed or accuracy.
* A friend id that points to a removed user stays in the cleaned file. The recommender skips it.
* A like is the only interaction counted.
