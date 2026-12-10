"""Shared model interface.

Owner: all three (agree on it as a group before writing model code).

Defines the four methods every model implements, quantum or classical,
so the experiments can treat all models the same way:
- fit(X, y): train on the data
- predict(X): return 0/1 class labels
- n_params(): number of trainable parameters
- training_cost(): circuit executions (VQC) or forward + backward passes (MLP)
"""
