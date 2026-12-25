# NeetCode Solutions

These are problems I've solved on my own, by hand. No AI, no copied answers, no looking at the solution first. Every file is my own code, written in NeetCode's in-browser editor and synced here when I submit.

I'm keeping every attempt, not just the final one. If you open a problem folder you'll see how I got there: the first version that half-worked, the bug I found, and the fix. The comments in the code are my real notes to myself, including the ones where I say my own solution is bad and why.

## Problems solved

| Problem | Topic | Approach | Time | Space | Attempts |
|---|---|---|---|---|---|
| [Max Consecutive Ones](Data%20Structures%20%26%20Algorithms/max-consecutive-ones) | Arrays | One pass with a running count that resets on 0, tracking the best seen | O(n) | O(1) | 2 |
| [Remove Element](Data%20Structures%20%26%20Algorithms/remove-element) | Arrays | In place: mark matches, then shift the kept values left by the number of gaps | O(n) | O(1) | 2 |
| [Dynamic Array](Data%20Structures%20%26%20Algorithms/dynamicArray) | Data structure design | Fixed block plus a size counter; doubles capacity when full, so push is amortized O(1) | O(1) amortized push | O(n) | 7 |
| [Singly Linked List](Data%20Structures%20%26%20Algorithms/singlyLinkedList) | Data structure design | Node class with a dummy head, so insert and remove at index 0 need no special case | O(1) head insert, O(n) get / tail insert / remove | O(n) | 6 |

All solutions are in Python.

## What I'd point out

- **Linked list:** my first version stored everything in a Python list instead of building a linked list. I went back and rewrote it with real nodes and a dummy head, because passing tests wasn't the point.
- **Remove Element:** my accepted solution works, but the comments explain why I'm not happy with it (I was thinking in distances instead of positions). The cleaner fix is a single read/write two-pointer pass, which is what I'd write next time.
- **Dynamic Array:** seven submissions, from a version that just wrapped a Python list to one that manages its own size and capacity and resizes by doubling.

## How the repo is organized

```
Data Structures & Algorithms/
  <problem>/
    submission-0.py   first attempt
    submission-1.py   next attempt
    ...
```

The highest-numbered submission is the latest. New problems are added automatically as I solve them on [NeetCode.io](https://neetcode.io).
