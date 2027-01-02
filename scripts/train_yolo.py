"""Fine-tune a YOLO segmentation checkpoint on a particle dataset."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Fine-tune a pretrained YOLO segmentation model. The dataset YAML must "
            "describe images and instance-polygon labels in Ultralytics YOLO format."
        )
    )
    parser.add_argument("--data", type=Path, required=True, help="Path to the dataset YAML file.")
    parser.add_argument(
        "--weights",
        default="yolov8s-seg.pt",
        help="Pretrained segmentation checkpoint or local .pt path (default: yolov8s-seg.pt).",
    )
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=8, help="Use -1 for automatic batch sizing.")
    parser.add_argument("--device", default=None, help="Ultralytics device, e.g. 0 or cpu; auto if omitted.")
    parser.add_argument("--project", type=Path, default=Path("runs/segment"))
    parser.add_argument("--name", default="particles")
    parser.add_argument("--patience", type=int, default=15)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.data.is_file():
        raise SystemExit(f"Dataset YAML was not found: {args.data}")
    if args.epochs < 1 or args.imgsz < 32 or args.batch == 0:
        raise SystemExit("epochs and imgsz must be positive, and batch cannot be zero.")

    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise SystemExit("Install project dependencies first: python -m pip install -r requirements.txt") from exc

    model = YOLO(args.weights)
    if model.task != "segment":
        raise SystemExit(
            f"{args.weights!r} is a {model.task!r} model. Use segmentation weights such as yolov8s-seg.pt."
        )

    train_options = {
        "data": str(args.data.resolve()),
        "epochs": args.epochs,
        "imgsz": args.imgsz,
        "batch": args.batch,
        "project": str(args.project),
        "name": args.name,
        "patience": args.patience,
        "plots": True,
    }
    if args.device is not None:
        train_options["device"] = args.device

    model.train(**train_options)
    best_weights = Path(model.trainer.best)
    if not best_weights.is_file():
        raise SystemExit(f"Training finished without a best checkpoint at {best_weights}")

    print(f"Best checkpoint: {best_weights.resolve()}")
    print("Running validation with the best checkpoint...")
    best_model = YOLO(str(best_weights))
    best_model.val(data=str(args.data.resolve()), imgsz=args.imgsz, plots=True)
    print("Review validation metrics and predicted masks on held-out images before using this model for measurements.")


if __name__ == "__main__":
    main()
