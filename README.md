# Shola Signal

Shola Signal is an offline wildlife survey workbench built for Ooty Hacks. Import recordings and camera frames, compare local model suggestions, review unfamiliar observations, and export the evidence behind each decision.

## Try the demo

The walkthrough starts with public FieldPack samples. Open **Start field tour** for the guided demo, or choose **Cross-check field evidence** to compare camera boxes or audio suggestions. In **Discovery**, inspect a recurring signal, record a review, and undo it or export the report.

## Run from source

1. Clone or download this repository. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Download `shola-demo-data.zip` from [Releases](https://github.com/M-Ibrahim-03/shola-signal/releases). Extract it into the repository root so `FieldPack/`, `Wildlife-Samples/`, and `.shola/` are adjacent to `app.py`. Keep the attribution files with the samples.
3. From the repository root, run

   ```sh
   uv sync --frozen --python 3.13
   uv run python -m scripts.setup_models
   uv run python -m unified.server
   ```

4. Open [Shola Signal](http://127.0.0.1:8888/). The initial setup downloads weights from their publishers and verifies their SHA-256 checksums. Inference runs locally afterward.

On Windows, `Start-Shola-Unified.cmd` also starts the app after setup.

## Models and evidence

| Evidence | Local processing |
|---|---|
| Audio | BirdNET+ species suggestions, YAMNet sound types and interference, and an optional ranking based on nearby audio windows |
| Images | SpeciesNet labels, MegaDetector regions with SpeciesNet crop suggestions, and exploratory CLIP matches |
| Discovery | Similarity using local BirdNET+ and DINOv2 embeddings, recurring observations, and reversible expert review |

On FieldPack development data, nearby windows raised audio top-five annotation agreement from **81/199 to 91/199**. The original camera model matched **12/16** categories, compared with **10/16** for the detector plus crop classifier. YAMNet surfaced insect labels on **14/16** positive examples. Species-level identification remains uncertain on novel wildlife and the installed demo contains zero independently verified audiovisual pairs. See [the demo guide](unified/README.md) and [the frozen evaluation](docs/ai/reports/fieldpack-v4-evaluation-v1.md).

## Tests and credits

`uv run pytest tests unified sprint scripts` runs the test suites. Some tests require the sample pack and model files. See [model download sources](scripts/setup_models.py), [FieldPack credits](FieldPack/README.md), [wildlife sample credits](Wildlife-Samples/CREDITS.md), and the license notices in `training/colab/` and `unified/second/weights/`.
