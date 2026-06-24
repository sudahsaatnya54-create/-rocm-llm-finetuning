from setuptools import setup, find_packages

setup(
    name="rocm-llm-finetuning",
    version="0.1.0",
    description="End-to-end LLM fine-tuning framework for AMD Instinct GPUs with LoRA, QLoRA, and full fine-tuning support using ROCm 6.x.",
    author="Developer",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "torch>=2.1.0",
        "numpy>=1.24.0",
        "pyyaml>=6.0",
    ],
)
