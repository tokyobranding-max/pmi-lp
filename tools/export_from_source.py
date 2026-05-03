#!/usr/bin/env python3
from pathlib import Path
import argparse
from PIL import Image


# Coordinates are normalized against the full LP reference image.
# Each crop keeps the original raster artwork exactly as it appears in the source.
CROPS = {
    "hero-bridge.png": (0.365, 0.035, 0.985, 0.230),
    "problem-invisible.png": (0.062, 0.300, 0.165, 0.370),
    "problem-measure.png": (0.368, 0.295, 0.500, 0.370),
    "problem-break.png": (0.700, 0.302, 0.830, 0.370),
    "solution-map.png": (0.090, 0.410, 0.665, 0.555),
    "dashboard-person.png": (0.660, 0.405, 0.930, 0.557),
    "flow-survey.png": (0.050, 0.610, 0.170, 0.685),
    "flow-interview.png": (0.225, 0.610, 0.365, 0.685),
    "flow-map.png": (0.420, 0.600, 0.570, 0.685),
    "flow-score.png": (0.615, 0.610, 0.760, 0.685),
    "flow-report.png": (0.800, 0.610, 0.935, 0.685),
    "comparison.png": (0.055, 0.735, 0.430, 0.825),
    "recommend.png": (0.480, 0.728, 0.935, 0.825),
    "price-project.png": (0.060, 0.855, 0.275, 0.920),
    "price-saas.png": (0.320, 0.855, 0.540, 0.920),
    "price-monthly.png": (0.595, 0.855, 0.805, 0.920),
    "pricing-person.png": (0.820, 0.825, 0.965, 0.920),
    "case-ma.png": (0.055, 0.940, 0.320, 0.992),
    "case-vc.png": (0.340, 0.940, 0.600, 0.992),
    "case-enterprise.png": (0.615, 0.940, 0.930, 0.992),
    "final-puzzle.png": (0.040, 0.970, 0.965, 1.000),
}


def crop_box(size, normalized):
    width, height = size
    left, top, right, bottom = normalized
    return (
        round(left * width),
        round(top * height),
        round(right * width),
        round(bottom * height),
    )


def main():
    parser = argparse.ArgumentParser(description="Export LP raster assets from the original reference image.")
    parser.add_argument("source", help="Path to the original LP image")
    parser.add_argument("--out", default="assets", help="Output directory")
    args = parser.parse_args()

    source = Path(args.source)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    image = Image.open(source).convert("RGBA")
    for filename, normalized in CROPS.items():
        crop = image.crop(crop_box(image.size, normalized))
        crop.save(out_dir / filename)
        print(out_dir / filename)


if __name__ == "__main__":
    main()
