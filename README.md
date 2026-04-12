# [SAAVG]

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## 📖 About The Project

This repository introduces **SAAVG**, a comprehensive multi-class dataset for **Visual Grounding** in Synthetic Aperture Radar (SAR) imagery.

**⚠️ IMPORTANT NOTICE REGARDING DATASET DISTRIBUTION:**
To strictly comply with the copyright and licensing terms of the original authors, this repository DOES NOT contain any original SAR images. We only provide the referring expressions and a utility script to help you extract the required images after you have legally downloaded the source datasets.

The text annotations cover images from the following datasets:
1. **[SAR-Airport_Dataset](https://www.scidb.cn/en/detail?dataSetId=ce0c58edc0d54b1c9f4ffcea45b4b49f)** — Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
2. **[A Multimodal Visible-SAR Dataset for Airport Detection in Remote Sensing Imagery](https://www.scidb.cn/en/detail?dataSetId=29765a93b1c54e3d9fac27dbc03b8214)** — Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
3. **[SAR-AIRcraft-1.0](https://radars.ac.cn/web/data/getData?newsColumnId=f896637b-af23-4209-8bcc-9320fceaba19)** — Academic/Research use only; commercial use is strictly prohibited.
4. **[HRSID](https://github.com/chaozhong2010/HRSID)** — Licensed under [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.en.html).

---

## 📂 Repository Structure

```text
Project/
│
├── process_images.py          # Script to extract and aggregate images
├── images_list.txt            # List of image filenames required for this project
│
├── HRSID_JPG/                 # Original HRSID dataset
├── SAR/                       # Original Multimodal Visible-SAR dataset
├── SAR-AIRCRAFT-1.0/          # Original SAR-AIRcraft dataset
└── SAR-Airport_Dataset/       # Original SAR-Airport dataset
