# Experimental Environment

## Recorded GPU Environments

| Component | Recorded Version |
|---|---|
| Python | 3.13.16 and 3.13.18 |
| PyTorch | 2.14.1+cu130 |
| NumPy | 2.4.6 |
| Pandas | 2.2.3 |
| CUDA | 13.0 |
| cuDNN | 92801 and 92900 |

## Original Environment Records

The following Notebook R records document the
experimental GPU environments:

- cell46_gpu_environment.json
- cell76S_session_environment.json
- cell77_inference_environment.json
- cellR6_current_gpu_environment.json

## Dependency Installation

The non-PyTorch Python dependencies are listed in
requirements.txt.

    python -m pip install -r requirements.txt

The corresponding PyTorch installation must be
selected separately based on the hardware platform
and CUDA compatibility.

The remaining package versions were not established
from the available environment records.

## Compatibility

Notebook R was developed using Google Colab and
Google Drive storage. Some cells depend on saved
checkpoints, intermediate resources and runtime
restoration procedures.

The complete standalone execution environment has
not yet been independently tested.

This document records the available original
experimental environment information rather than
claiming cross-platform reproducibility.
