# Sample image check

This is an exploratory check of the OpenCV methods against eight annotated images from the public [MiNa dataset](https://github.com/naviiidz/MiNa-dataset). The archive was downloaded from its [Zenodo record](https://doi.org/10.5281/zenodo.23627019) and kept out of the repository. The images cover four polymer groups and include low- and high-count examples.

The analyzer used Otsu thresholding, bright foreground, a 3 px cleanup kernel, one cleanup iteration, and a 20 px² minimum particle area. The table compares annotation counts with the analyzer output. These are exploratory full-image examples, not a held-out benchmark.

| Group | Image | Annotated | Contours | Watershed |
| --- | --- | ---: | ---: | ---: |
| PE | PE 2000X | 2 | 24 | 1,040 |
| PE | PE 1000x | 114 | 23 | 20 |
| PET | PS 5000X | 3 | 23 | 111 |
| PET | PETL 200X | 642 | 35 | 98 |
| PP | PP 500-1 | 10 | 21 | 38 |
| PP | PP 1000x3 | 1,045 | 25 | 20 |
| PS | PS 500X 3D L2 | 72 | 106 | 2 |
| PS | PSLFT 200X | 1,098 | 755 | 128 |

These results show that automatic thresholding alone is not reliable on all noisy, dense SEM images. Use the overlay to tune foreground polarity, threshold, cleanup, watershed sensitivity, and minimum area. This check does not establish measurement accuracy. A YOLO model trained and validated for the target particle type would be needed for reliable automated results in that domain.
