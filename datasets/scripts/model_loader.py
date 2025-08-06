#!/usr/bin/env python3
"""
Model loading utilities for Make Data Count competition.
This script provides easy model loading functions for Kaggle notebooks.
"""

import os
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

def get_available_models(base_path="/kaggle/input/make-data-count-offline-models"):
    """List all available offline models."""
    models_dir = Path(base_path) / "models"
    if not models_dir.exists():
        return []
    
    available = []
    for model_dir in models_dir.iterdir():
        if model_dir.is_dir() and (model_dir / "config.json").exists():
            metadata_path = model_dir / "metadata.json"
            if metadata_path.exists():
                import json
                with open(metadata_path) as f:
                    metadata = json.load(f)
                    available.append({
                        'name': metadata['model_name'],
                        'path': str(model_dir),
                        'priority': metadata['priority']
                    })
    
    return sorted(available, key=lambda x: x['priority'])

def load_model(model_name_or_path, device=None):
    """Load a model from local files with proper configuration."""
    
    if device is None:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    # Handle different input formats
    if '/' not in str(model_name_or_path):
        # Short name provided, construct full path
        base_path = "/kaggle/input/make-data-count-offline-models/models"
        model_path = os.path.join(base_path, model_name_or_path)
    else:
        model_path = model_name_or_path
    
    print(f"Loading model from: {model_path}")
    
    # Load tokenizer
    tokenizer = AutoTokenizer.from_pretrained(
        model_path,
        local_files_only=True,
        use_fast=True
    )
    
    # Load model
    model = AutoModelForSequenceClassification.from_pretrained(
        model_path,
        local_files_only=True,
        torch_dtype=torch.float16 if device.type == 'cuda' else torch.float32
    )
    
    model = model.to(device)
    model.eval()
    
    return tokenizer, model

def load_primary_model(device=None):
    """Load the primary (best) model available."""
    models = get_available_models()
    
    if not models:
        raise ValueError("No offline models found!")
    
    # Find primary model
    primary_models = [m for m in models if 'scibert' in m['name'].lower()]
    if primary_models:
        model_info = primary_models[0]
    else:
        # Fallback to first available
        model_info = models[0]
    
    print(f"Loading primary model: {model_info['name']}")
    return load_model(model_info['path'], device)

# Example usage
if __name__ == "__main__":
    print("Available models:")
    for model in get_available_models():
        print(f"  - {model['name']} (priority: {model['priority']})")
    
    # Load primary model
    tokenizer, model = load_primary_model()
    print(f"\nLoaded model with {model.config.num_labels} labels")
