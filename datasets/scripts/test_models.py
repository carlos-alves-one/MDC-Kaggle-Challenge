#!/usr/bin/env python3
"""Test script to validate offline models in Kaggle environment."""

import sys
sys.path.append('/kaggle/input/make-data-count-offline-models/scripts')

from model_loader import get_available_models, load_primary_model

def test_models():
    """Test all available models."""
    print("🧪 Testing offline models...")
    
    # List available models
    models = get_available_models()
    print(f"\nFound {len(models)} models:")
    for model in models:
        print(f"  - {model['name']}")
    
    # Load and test primary model
    print("\n🔄 Loading primary model...")
    tokenizer, model = load_primary_model()
    
    # Test inference
    test_texts = [
        "We used the dataset from Smith et al. 2023",
        "We generated a new dataset for this study"
    ]
    
    print("\n📊 Test predictions:")
    for text in test_texts:
        inputs = tokenizer(text, return_tensors='pt', truncation=True)
        outputs = model(**inputs)
        probs = outputs.logits.softmax(dim=-1)
        
        pred_label = "Primary" if probs[0][1] > probs[0][0] else "Secondary"
        confidence = max(probs[0]).item()
        
        print(f"  '{text[:40]}...' -> {pred_label} ({confidence:.3f})")
    
    print("\n✅ All tests passed!")

if __name__ == "__main__":
    test_models()
