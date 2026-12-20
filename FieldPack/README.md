# Shola Signal rehearsal data

Run a blind batch over the nine FLAC files in this folder, the five rain WAVs in noise/ and the 16 JPGs in camera/. Keep replay/, CSVs and all filenames out of model features. The four WAVs and three PNGs under replay/ are excerpts and previews of the originals. Never count them as additional observations. The sources below are independent. No camera image here is paired with a Western Ghats recording.

## Listen first

1. Play replay/0001-overlap.wav (source seconds 1–7). From 1.6 to 2.3 seconds into this excerpt, the source labels indicate both Greenish Warbler and Gray-headed Canary-Flycatcher.
2. Open replay/0184.png, 0185.png and 0186.png together and play the matching WAVs at the same gain. All show seconds 37–47 of the respective file, 0–8 kHz, low frequencies at the bottom. The first annotated interval begins one second into each excerpt. All three files have identical annotation sequences after removing their names. Treat this as a review flag. The recordings are distinct.
3. For a blind exercise exclude Malabar Whistling-Thrush (mawthr1) from the local gallery and all species-name outputs used for decisions. Check the held-out rows only after ranking. File 0314 at 4.6–5.4 s, 0336 at 6.7–7.7 s and 0359 at 100.1–100.9 s are annotated examples. Their shared label does not imply identical call types.
4. Keep the camera exercise separate. Use two raccoon and two bobcat frames as references. Treat the remaining frames as queries, with coyotes outside the local species list and empty scenes as backgrounds. Four frames per category are for smoke testing. Inspect every frame for visibility. The five rain clips all come from ESC fold 1, so use them as demonstrations only.

## Provenance and changes

* Vijay Ramesh, Stefan Kahl and colleagues, [A collection of fully-annotated soundscape recordings from the Western Ghats in India](https://zenodo.org/records/16881041), version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Nine original FLAC files, species.csv, 338 corresponding annotation rows exported to CSV. The replay WAVs are cut and converted to 16-bit PCM. PNGs are FFmpeg spectrograms. Original CSV frequency headers specify Hz. Treat ???? as unmapped. The full annotation table is in ../work/annotation.csv.
* Sara Beery, Grant Van Horn and Pietro Perona, [Recognition in Terra Incognita, ECCV 2018, Caltech Camera Traps](https://lila.science/datasets/caltech-camera-traps). Unchanged US images with selected metadata columns in cameras.csv including rights holders. See Caltech-license.html and [CDLA Permissive](https://cdla.io/permissive-1-0/). Camera times are source values with no timezone inferred.
* Karol J. Piczak, [ESC dataset](https://github.com/karolpiczak/ESC-50), 2015, [DOI](https://doi.org/10.1145/2733373.2806390). Five unchanged rain examples tagged ESC-10, CC BY. Source recordings by cognito perceptu, uberhuberman, Walter_Odington, palem and vibe_crc. See ESC-license.txt lines 436–440 and noise.csv for IDs.
