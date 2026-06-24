# Rocm Llm Finetuning

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![ROCm 6.x](https://img.shields.io/badge/ROCm-6.x-orange.svg)](https://rocm.docs.amd.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-ee4c2c.svg)](https://pytorch.org/)

End-to-end LLM fine-tuning framework for AMD Instinct GPUs with LoRA, QLoRA, and full fine-tuning support using ROCm 6.x.

---

## Features

- **LoRA & QLoRA fine-tuning on ROCm**
- **DeepSpeed ZeRO-3 integration**
- **Multi-GPU distributed training via RCCL**
- **Automatic mixed precision (FP16/BF16)**
- **Wandb & TensorBoard logging**
- **Supports Llama, Mistral, Qwen, Phi architectures**
- **Custom dataset loaders (JSONL, CSV, Parquet)**
- **Gradient checkpointing for memory efficiency**

---

## Requirements

- **GPU**: AMD Instinct MI250X, MI300X, or compatible CDNA GPU
- **OS**: Ubuntu 22.04 / 24.04
- **ROCm**: 6.1+
- **Python**: 3.10+

---

## Installation

```bash
git clone https://github.com/user/rocm-llm-finetuning.git
cd rocm-llm-finetuning
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

---

## Quick Start

```bash
# Run training
python -m src.train --config configs/default.yaml

# Run inference
python -m src.inference --model checkpoints/best.pt --input data/sample
```

---

## Project Structure

```
rocm-llm-finetuning/
├── README.md
├── LICENSE
├── requirements.txt
├── setup.py
├── configs/
│   └── default.yaml
├── src/
│   ├── __init__.py
│   ├── train.py
│   └── inference.py
├── tests/
│   └── test_basic.py
└── docs/
    └── architecture.md
```

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

*Built for the AMD GPU ecosystem. Not affiliated with or endorsed by AMD.*
