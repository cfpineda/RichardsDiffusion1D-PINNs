# RichardsDiffusion1D-PINNs | thesis reproducibility package

This reproducibility edition accompanies the thesis on PINNs for the one-dimensional Richards diffusion equation with exponential diffusivity, D(theta) = D0 exp[beta(theta-theta0)]. The earlier Hall mortar implementation is preserved on `legacy-hall`.

## Install

Clone the repository, then run JupyterLab from the repository root with Python 3.10 or later.

```bash
git clone https://github.com/cfpineda/RichardsDiffusion1D-PINNs.git
cd RichardsDiffusion1D-PINNs
python -m pip install -r requirements.txt
jupyter lab
```

Choose the appropriate PyTorch build for your CPU/GPU. The requirements are compatibility suggestions, not the archived training environment lock.

## Inference without training

Open [the inference quickstart](notebooks/inference_quickstart.ipynb), set `MATERIAL_KEY`, and run all cells. Checkpoint widths use `d100` for 100 neurons per layer. Existing `N100` filenames also work; `Nint40000` still identifies the interior points. New training runs save with `d`. The bundled checkpoints correspond to thesis-selected seeds 9, 7, 4, 6, and 13 in MAT01–05 order. To evaluate a model you trained, set `CHECKPOINT_PATH` to the saved `.pt` path and set `MATERIAL_KEY` to its material. The native-grid relative L2 quicklook is not the thesis metric. Only load trusted PyTorch checkpoints.

## Train

Open [the training notebook](notebooks/RichardsDiffusion1D-PINNs_training_v01.ipynb). In Celda 2, set `CONFIG["material"]["clave"]` and `CONFIG["hardware"]["semilla"]` (0–14). Run cells 0–7. The five FEM CSVs in `data/` are used locally; no access to the author's Drive is required. Defaults: 8 hidden layers, 100 neurons, GELU, 40,000 interior points, 15,000 Adam epochs, 10% mini-batches, full-batch L-BFGS; adaptive weights and RAD in Adam. GPU recommended. Celda 7 saves the checkpoint in `models/`. Choose an unused seed or move an existing checkpoint before repeating a run with the same material, seed, and configuration.

## Full inference and robustness

Open [the inference and robustness notebook](notebooks/RichardsDiffusion1D-PINNs_inference_robustness_v02.ipynb). It requires the full set of 15 checkpoints for each selected material, named using the training notebook convention. Only five representative checkpoints are bundled; obtain or train the other seeds for robustness. By default the plots render with Matplotlib, without LaTeX. For original thesis typography, set `USAR_LATEX_TESIS = True` in inference Celda 0 and install a LaTeX distribution including newtxtext, newtxmath and dvipng. Results are written to `PINN_results/`. Run Celda 12 once Celda 8 outputs exist for all five materials. The optional evidence ZIP export in Celda 10 is disabled by default. The full robustness run has not been reproduced here.

## Source fidelity and changes

- Canonical training_v01 and inference_robustness_v02 were obtained from the author's notebook archive. Training_v02 is explicitly excluded.
- Training: removed execution outputs and exploratory post-training cells, replaced Drive identifiers with local placeholders, removed Drive downloading, added local data guard, root detection and a no-overwrite checkpoint guard. Saved training source had Nint=100000; set 40000 to match the prescribed definitive inference configuration. Default material/seed set to DaianMortar/9. Training functions and checkpoint format retained.
- Full inference: cleared outputs and removed final informal notes; replaced Colab mounting, Drive API and automatic system package installation with a local storage adapter. Numerical methods and seed selection retained. Evidence ZIP export is opt-in because it requires the separate archived methodology file. LaTeX plotting still requires system dependencies.
- Quickstart: new convenience notebook using canonical loading and prediction functions; not a source of thesis figures or reported metrics.
- Five FEM reference CSVs and five original representative checkpoints are copied unchanged. `material_parameters.csv` is derived from the canonical training material catalog. See `SHA256SUMS.txt` for artifact checksums.
- No license is specified in this edition.

## Validation

See [VALIDATION.md](VALIDATION.md) for completed tests and limitations. The original checkpoints retain their historical experiment metadata.

## Full reproduction with archived artifacts

The files already on this branch support the quickstart. Full reproduction requires the separate archive of original checkpoints: 75 final runs (15 per material) and 70 Daian sensitivity configurations, with one checkpoint shared between the two analyses. Those additional checkpoints are not included in this change. Do not mix different checkpoint contents under the same scientific identifier. Byte-identical `N`/`d` aliases are accepted; when both exist, readers prefer `d`. Inference preserves historical result filenames so manuscript links and archived comparisons still work. Use `data/` for new archives; the notebooks also accept the older `datos/` directory when `data/` does not exist.

1. Place the original checkpoints in `models/` and the five matching FEM CSVs in `data/`; retain the filenames used by the notebooks. Load checkpoints only from a trusted source.
2. Run all cells of [the local sensitivity notebook](notebooks/RichardsDiffusion1D-PINNs_sensitivity_local.ipynb) in Jupyter. It exports the activation/interior-points table and both architecture tables to `results/sensitivity/`.
3. Run all cells of the inference and robustness notebook in all-material mode to regenerate the per-material results and cross-material summary from the saved checkpoints. The default plots require no LaTeX. Use the optional thesis typography setting for NewTX fonts.
4. If you have the separately archived comparison outputs, run `python verify_outputs.py --reference-dir /path/to/reference-csvs --sensitivity-reference /path/to/sensitivity_expected_v11.json`. The reference directory should contain the archived per-material and inter-material CSVs. The sensitivity reference JSON maps the three output filenames to lists of `[mantissa, exponent]` pairs in table order. These reference artifacts are not part of the code-only change.

In a CPU test using the original artifacts, the three sensitivity tables matched the v11 manuscript at printed precision, the 150 per-seed relative ℓ² values matched their archived counterparts within 2 × 10⁻⁷, and 26 plot PDFs were generated in preview mode. Thesis LaTeX typography and bit-for-bit PDF reproduction were not verified. These tests reused saved checkpoints; they did not retrain the models or regenerate the FEM reference in COMSOL.
