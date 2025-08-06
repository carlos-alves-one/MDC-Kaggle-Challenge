# Make Data Count - Offline Transformer Models (Enhanced)

This dataset contains pre-downloaded transformer models optimized for the Make Data Count competition.

## 🚀 Quick Start

```python
# Add this dataset as input to your Kaggle notebook
# Models available at: /kaggle/input/your-dataset-name/

import sys
sys.path.append('/kaggle/input/your-dataset-name/scripts')
from model_loader import load_primary_model

# Load the best available model
tokenizer, model = load_primary_model()

# Use for predictions
text = "We used the dataset from previous research"
inputs = tokenizer(text, return_tensors='pt', truncation=True)
outputs = model(**inputs)
```

## 📦 Models Included

### prajjwal1/bert-tiny
- **Priority**: fallback
- **Path**: models/bert_tiny
- **Description**: BERT Tiny - minimal resource requirements
### allenai/scibert_scivocab_uncased
- **Priority**: primary
- **Path**: models/scibert_scivocab_uncased
- **Description**: SciBERT - optimal for scientific text classification
### bert-base-uncased
- **Priority**: secondary
- **Path**: models/bert_base_uncased
- **Description**: BERT Base - robust general-purpose model
### distilbert-base-uncased
- **Priority**: secondary
- **Path**: models/distilbert_base_uncased
- **Description**: DistilBERT - efficient general-purpose model

## 🔧 Features

- ✅ Complete offline compatibility (no internet required)
- ✅ Multiple model formats (pytorch_model.bin, model.safetensors)
- ✅ Pre-configured for binary classification (Primary/Secondary)
- ✅ Optimized tokenizer settings (max_length=256)
- ✅ Helper scripts for easy loading
- ✅ Validation and testing utilities

## 📊 Model Configuration

All models are configured with:
- `num_labels`: 2
- `id2label`: {0: "Secondary", 1: "Primary"}
- `max_length`: 256 (optimized for competition)

## 🧪 Testing

Run the test script to validate models:

```python
exec(open('/kaggle/input/your-dataset-name/scripts/test_models.py').read())
```

## 📁 Directory Structure

```
kaggle_model_dataset/
├── models/
│   ├── scibert_scivocab_uncased/
│   ├── distilbert_base_uncased/
│   ├── bert_base_uncased/
│   └── bert_tiny/
├── scripts/
│   ├── model_loader.py
│   └── test_models.py
├── configs/
│   └── model_configs.json
└── README.md
```

## 🎯 Competition Usage

1. Upload this dataset to Kaggle
2. Add as input to your competition notebook  
3. Use the model_loader utilities for easy model access
4. Models are ready for immediate inference - no training required!

## ⚡ Performance Tips

- Use GPU when available for faster inference
- Process documents in batches for efficiency  
- The SciBERT model typically gives best results for scientific text
- DistilBERT offers good balance of speed and accuracy

---

Created for: Make Data Count - Finding Data References
Target Metric: F1 Score ≥ 85%
