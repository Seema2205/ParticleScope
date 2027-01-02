# ParticleScope

ParticleScope analyzes microscope and optical images with OpenCV. It detects particles using contours or watershed segmentation, measures their size, and displays a particle size distribution.

## Live app

Open [ParticleScope on Streamlit Community Cloud](https://particlescope-dpcpuldftjszb7y9pa7esq.streamlit.app/).

## Features

- Upload one or several images and adjust threshold and minimum particle area.
- Upload a video and sample frames at a chosen interval.
- Choose contours or watershed, or try the bundled YOLOv8-seg demo model and upload custom particle-trained weights.
- Tune thresholding, noise cleanup, and watershed splitting.
- View a numbered segmentation overlay.
- Download the overlay as a PNG image.
- Measure particle area, equivalent diameter, axes, aspect ratio, and centroid.
- Summarize sizes with D10, D50, and D90 percentiles.
- View size distribution charts and download measurements as CSV.
- Compare particle counts across uploaded images.
- CSV reports retain raw pixel values and label calibrated result columns with their units.
- Measurement exports include the source image/frame and the settings used for each result.
- View detections per sampled video frame and download frame counts.
- Download the sampled video preview overlays together as a ZIP file.

## Run locally

Python 3.10 or newer is recommended.

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

## YOLOv8 segmentation

The repository includes `weights/yolov8x-seg.pt` from the [Ultralytics YOLOv8 release assets](https://github.com/ultralytics/assets/releases/tag/v8.3.0), stored with Git LFS. The official `yolov8x.pt` is a detection model; the segmentation counterpart is `yolov8x-seg.pt`, which returns the object masks this analyzer measures. YOLOv8's public pretrained models use COCO classes, so they can demonstrate the mask workflow on familiar objects but are not trained to recognize microscope particles. For particle measurements, upload or train weights for the particle types in your images. See the [Ultralytics segmentation guide](https://docs.ultralytics.com/tasks/segment/) and [YOLOv8 model list](https://docs.ultralytics.com/models/yolov8/).

### Optional: fine-tune YOLO for particles

The project uses pretrained YOLOv8-seg weights and OpenCV methods; training is not required. The bundled weights are a general COCO demo, not a particle model. If you need YOLO to recognize a specific particle domain, fine-tuning on matching labeled data is optional. [MiNa](https://github.com/naviiidz/MiNa-dataset) contains SEM micro- and nanoplastic particles and provides YOLO segmentation labels; its dataset is licensed CC BY 4.0. Download it from the [MiNa Zenodo record](https://doi.org/10.5281/zenodo.23627019), follow its preparation instructions, and use a dataset YAML that points to YOLO-format instance polygon labels.

Fine-tune from a smaller segmentation checkpoint (the first run downloads it if needed):

```powershell
python scripts/train_yolo.py --data path/to/particles.yaml --weights yolov8s-seg.pt --epochs 50 --imgsz 640
```

The script saves training output under `runs/segment/particles/` and validates the best checkpoint. Review the validation metrics and masks on held-out images before using it for measurements. In ParticleScope, choose **YOLOv8-seg** and upload `runs/segment/particles/weights/best.pt`. Cite the dataset and follow its license when sharing derived weights or results.

The histogram and cumulative distribution are interactive Plotly charts: hover for values, drag to zoom, and use the chart toolbar to pan or reset the view. You can choose which curve to show and adjust histogram bins in the sidebar.

## Calibration

Set **Microns per pixel** to the known distance in microns divided by its measured pixel length. Leave it at `1` to work in pixels.

## Limitations

Watershed may over-split or miss touching particles, so check the overlay and adjust the threshold. In an exploratory check on eight public SEM microplastic images, the current threshold methods did not consistently match the provided particle counts; see [sample evaluation notes](docs/sample-evaluation.md). Generic COCO YOLO weights may not detect microscope particles. Video detections are counted per sampled frame; particles are not tracked between frames. Some video codecs may not open in OpenCV; H.264 MP4 is recommended. The project statement's 2-minute demo video is not included in this repository yet.
