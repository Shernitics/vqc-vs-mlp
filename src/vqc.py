"""Variational quantum classifier (VQC).

Owner: Person 2.

The quantum model, built in Qiskit:
- Encode each data point as rotation angles (angle encoding with RY)
- Apply trainable layers of RY and RZ rotations linked by CNOTs
- Measure <Z> and turn its sign into a class
- Train the angles with a classical optimizer, using the parameter-shift rule for gradients

Also supports the two optional variants: without CNOTs (entanglement
ablation) and on a noisy simulator.
"""
