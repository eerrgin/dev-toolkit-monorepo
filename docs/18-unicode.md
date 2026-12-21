# Unicode Text

Python strings contain Unicode code points, not bytes. Visually similar text can have different underlying representations, especially when accents are involved.

Normalize text only when the task requires it. Case folding is more suitable than lowercasing for caseless comparisons. Do not discard accents in user-facing content unless that is an explicit product requirement.
