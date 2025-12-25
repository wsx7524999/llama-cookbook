# Copyright (c) Meta Platforms, Inc. and affiliates.
# This software may be used and distributed according to the terms of the Llama Community License Agreement.

"""
Llama Cookbook - Privacy Agent with MCP/CLI Support

A companion project to the Llama models providing examples for fine-tuning,
inference, and privacy-focused AI assistant capabilities.
"""

__version__ = "0.0.5.post1"

# Export main components
from llama_cookbook.finetuning import main as finetuning_main

__all__ = [
    "__version__",
    "finetuning_main",
]
