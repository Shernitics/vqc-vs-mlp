"""Dataset loading and preprocessing.

Owner: Person 1.

Loads the make_moons dataset, scales the two features to [0, pi] so the
VQC can use them as rotation angles, and makes one fixed train/test split
(with a fixed random seed) that every model uses.
"""
