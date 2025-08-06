# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a machine learning competition repository for the "Make Data Count - Finding Data References" Kaggle challenge. The project focuses on identifying and classifying research data citations in scientific literature as either Primary (generated for the study) or Secondary (reused from existing sources).

**Competition Goal**: Achieve F1-Score ≥ 0.85 for citation detection and classification
**Target Metric**: F1 Score balancing precision and recall
**Processing Constraints**: <16GB memory, <9 hours runtime, offline operation

## Architecture Overview

The system consists of three main components:

### 1. Document Processing Layer
- **PDF Processing**: Multi-method extraction (PyPDF2, pdfplumber, PyMuPDF) with fallback hierarchy
- **XML Processing**: JATS/NLM format parsing with structured text extraction  
- **Text Cleaning**: Handles ligatures, headers/footers, whitespace normalization

### 2. Model Assets (`datasets/models/`)
Pre-cached transformer models for offline execution:
- **SciBERT** (`scibert_scivocab_uncased`): Primary model optimized for scientific text
- **BERT Base** (`bert_base_uncased`): Secondary general-purpose model  
- **DistilBERT** (`distilbert_base_uncased`): Efficient lightweight option
- **BERT Tiny** (`bert_tiny`): Fallback for resource constraints

### 3. Citation Processing Pipeline
- **Pattern Detection**: DOI formats, accession IDs from major repositories (GEO, PDB, ArrayExpress)
- **Feature Engineering**: Lexical, positional, semantic, and contextual features
- **Classification**: Ensemble approach combining transformer models with rule-based components
- **Post-processing**: Deduplication, consistency checks, confidence filtering

## Key Development Commands

### Model Management
```python
# Load primary model (SciBERT)
from datasets.scripts.model_loader import load_primary_model
tokenizer, model = load_primary_model()

# Test all available models
exec(open('datasets/scripts/test_models.py').read())

# List available models
from datasets.scripts.model_loader import get_available_models
models = get_available_models()
```

### Testing and Validation
```python
# Run model validation tests
python datasets/scripts/test_models.py

# Test text processing pipeline
python -c "from model_loader import load_primary_model; tokenizer, model = load_primary_model(); print('Models loaded successfully')"
```

### Data Processing
- All models configured for binary classification: `{0: "Secondary", 1: "Primary"}`  
- Maximum sequence length: 256 tokens (optimized for competition data)
- Offline operation required - all models cached in `datasets/models/`

## Implementation Strategy

### Agent-Based Architecture (from docs/mdc-tasks.md)
The project leverages specialized processing agents:
- **citation-detective**: Pattern refinement and citation detection
- **feature-architect**: Advanced feature engineering  
- **model-tuner**: Ensemble optimization
- **doc-processor**: Document processing and text extraction
- **performance-optimizer**: System-level improvements

### Performance Targets
- **Week 1**: F1 0.60-0.70 (baseline pipeline)
- **Week 2**: F1 0.75-0.80 (feature engineering, initial models)  
- **Week 3**: F1 0.82-0.85 (ensemble optimization)
- **Week 4**: F1 ≥0.85 (production ready)

## Citation Detection Patterns

The system handles multiple citation formats:

### DOI Patterns
- Standard: `https://doi.org/10.1371/journal.pone.0303785`
- Bare format: `10.1371/journal.pone.0303785`  
- In-text variations: `doi:10.1371/journal.pone.0303785`

### Repository Accession IDs
- **GEO**: `GSE12345`, `GDS123`, `GPL123`
- **PDB**: `PDB 1Y2T`, `1Y2T`  
- **ArrayExpress**: `E-MEXP-568`, `A-AFFY-123`
- **ENA**: `PRJE43395`

## Key Files and Structure

```
/
├── datasets/                    # Model assets and utilities
│   ├── models/                  # Pre-cached transformer models
│   │   ├── scibert_scivocab_uncased/    # Primary model
│   │   ├── bert_base_uncased/           # Secondary model
│   │   ├── distilbert_base_uncased/     # Efficient option
│   │   └── bert_tiny/                   # Fallback model
│   ├── scripts/
│   │   ├── model_loader.py      # Model loading utilities
│   │   └── test_models.py       # Model validation tests
│   ├── configs/
│   │   └── model_configs.json   # Model configuration metadata
│   └── README.md                # Dataset documentation
├── docs/                        # Competition and technical documentation
│   ├── mdc-competition.md       # Competition rules and requirements
│   ├── mdc-prd.md              # Product requirements document  
│   └── mdc-tasks.md            # Detailed implementation roadmap
└── CLAUDE.md                   # This file
```

## Critical Constraints

### Kaggle Competition Requirements
- **Memory**: <16GB for processing 2,600 test documents
- **Runtime**: <9 hours total execution time  
- **Processing Speed**: <12 seconds per document target
- **Internet**: Disabled - all models must be pre-cached
- **Output**: CSV format with `(article_id, dataset_id, type)` tuples

### Model Configuration
All models pre-configured with:
- `num_labels`: 2
- `id2label`: {0: "Secondary", 1: "Primary"}  
- `max_length`: 256 tokens
- Binary cross-entropy loss function

## Development Guidelines

### Model Loading
Always use the provided `model_loader.py` utilities for consistent model loading:
```python
# Use this pattern for model loading
from datasets.scripts.model_loader import load_primary_model
tokenizer, model = load_primary_model()

# Not this:
# model = AutoModel.from_pretrained("scibert") # Will fail offline
```

### Performance Optimization
- Implement mixed precision (FP16) for GPU efficiency
- Use gradient checkpointing for memory optimization
- Batch processing for inference speed
- Model quantization where appropriate

### Error Handling
- Multiple PDF extraction methods with automatic fallback
- Graceful degradation for corrupted/unreadable documents  
- Comprehensive error logging and recovery mechanisms
- Edge case handling for unusual document formats

### Testing Approach
- Cross-validation with stratified splits
- Domain-specific validation across scientific disciplines
- Edge case testing with synthetic and real examples
- Performance regression testing for optimization changes

This repository is competition-focused with emphasis on achieving high F1 scores while meeting strict computational constraints for offline execution.