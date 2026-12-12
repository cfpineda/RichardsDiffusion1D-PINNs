# Validation of this distribution draft

- All three notebooks passed nbformat validation and IPython/Python syntax compilation.
- All five original representative checkpoints loaded and produced finite predictions on the matching FEM native grid on CPU. The quickstart plotting cell ran for Sarpy Loam using a noninteractive backend.
- Canonical checkpoint metadata confirms the same shared configuration for all five (L8/N100/GELU, 40,000 interior points, 15,000 Adam epochs, 10% mini-batch, Adam + L-BFGS, shared adaptive parameters). Domain lengths in material_parameters.csv are from checkpoint metadata.
- Reduced Daian Mortar training smoke test passed: 80 interior points, 20 points per IC/BC term, 2 Adam epochs, L-BFGS max_iter=2, CPU. It wrote a new checkpoint in a temporary directory. This is not a reproduction of the thesis training run and did not reach the adaptive-weight or RAD update thresholds.
- Full 75-run training and full robustness/LaTeX export were not executed. The package contains 5 of 75 original checkpoints.

Validation environment: Python 3.13.5, PyTorch 2.10.0+cpu, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib 3.10.8.

## Publication checks

The final notebooks passed code-cell syntax checks. All 10 bundled artifact checksums match. The local batch adapter resolved all five checkpoints and FEM datasets, and the disabled evidence ZIP step was checked in both single-material and batch dispatch. These checks did not rerun model training, numerical inference, or full robustness.
