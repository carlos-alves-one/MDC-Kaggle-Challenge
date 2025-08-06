# Git Workflow Guide - Make Data Count Kaggle Competition

## Repository Overview

This repository follows a competition-focused Git workflow optimized for the 30-day Make Data Count challenge timeline. The workflow integrates with our agent-based architecture and performance milestones.

## Branch Strategy

### Main Branches
- **`main`**: Production-ready code, always deployable to Kaggle
- **`develop`**: Integration branch for features (if needed for team collaboration)

### Development Branches

#### Feature Branches (Weeks 1-3)
- `feature/baseline-pipeline` - Week 1: PDF/XML processing, basic detection
- `feature/citation-detection` - Week 2: Pattern recognition, citation-detective agent
- `feature/feature-engineering` - Week 2: Feature extraction, feature-architect agent  
- `feature/model-training` - Week 2-3: SciBERT, BioBERT, ensemble training
- `feature/ensemble-optimization` - Week 3: Model combination, ensemble-architect agent
- `feature/performance-optimization` - Week 4: Speed/memory optimization

#### Agent-Specific Branches
- `agent/citation-detective` - Days 8-10: Pattern refinement
- `agent/feature-architect` - Days 11-12: Advanced feature engineering
- `agent/model-tuner` - Days 15-17: Ensemble optimization
- `agent/performance-optimizer` - Days 25-26: System optimization
- `agent/deployment-guardian` - Days 27-30: Final validation

#### Hotfix Branches
- `hotfix/performance` - Critical performance issues affecting F1 score
- `hotfix/memory` - Memory constraint violations (>16GB)
- `hotfix/speed` - Processing speed issues (>12s per document)

## Commit Message Format

### Convention
```
type(scope): brief description

[optional body with performance impact]
[optional footer with metrics]
```

### Types
- `feat`: New feature (citation detection, model improvement)
- `fix`: Bug fix (extraction errors, classification issues)  
- `perf`: Performance improvement (speed, memory, F1 score)
- `refactor`: Code restructuring without functionality change
- `docs`: Documentation updates (competition rules, API docs)
- `test`: Adding or updating tests
- `chore`: Maintenance tasks (dependency updates, cleanup)

### Scopes
- `citation-detection`: Citation pattern recognition and extraction
- `feature-eng`: Feature engineering and extraction
- `model-training`: Model training, fine-tuning, validation
- `doc-processing`: PDF/XML text extraction and cleaning
- `ensemble`: Model combination and ensemble methods
- `optimization`: Performance, memory, or speed improvements
- `validation`: Testing, evaluation, metrics tracking
- `config`: Configuration files, model metadata

### Examples

```bash
# Week 1: Foundation
feat(doc-processing): add multi-method PDF extraction with fallback hierarchy
fix(citation-detection): handle malformed DOI patterns in XML documents
perf(doc-processing): optimize text cleaning for 3x faster processing

# Week 2: Models  
feat(model-training): implement SciBERT classifier for F1 0.78 baseline
perf(feature-eng): add semantic proximity features improving F1 by 0.05
fix(model-training): resolve GPU memory issues in batch processing

# Week 3: Optimization
feat(ensemble): combine SciBERT + BioBERT for F1 0.83 performance  
perf(optimization): reduce inference time to 8s per document
refactor(citation-detection): modularize pattern detection for maintainability

# Week 4: Production
perf(optimization): achieve <16GB memory constraint for 2,600 documents
feat(validation): implement cross-domain testing across scientific disciplines
fix(ensemble): resolve prediction inconsistencies in edge cases
```

## Performance Tracking in Commits

### Include Metrics When Relevant
```bash
# Performance improvements
perf(model-training): optimize SciBERT for F1 0.79 → 0.82

# Memory optimizations  
perf(optimization): reduce memory usage from 18GB → 14GB via gradient checkpointing

# Speed improvements
perf(doc-processing): batch processing reduces time from 15s → 9s per document
```

### Agent Performance Tracking
```bash
# Agent-specific improvements
feat(agent/citation-detective): pattern refinement improves detection recall +0.15
perf(agent/model-tuner): ensemble optimization achieves F1 0.84 (+0.06)
fix(agent/doc-processor): robust XML parsing handles 95% of edge cases
```

## Competition Workflow

### Daily Workflow (Days 1-30)

1. **Start of Day**
   ```bash
   git status
   git pull origin main  # If team repo
   git checkout -b feature/day-N-task
   ```

2. **Development Cycle**
   ```bash
   # Make changes
   git add -A
   git commit -m "feat(scope): implement feature with performance impact"
   
   # Test performance
   python -m pytest tests/
   python scripts/validate_constraints.py  # Check memory/speed
   ```

3. **End of Day** 
   ```bash
   # Merge back to main for single developer
   git checkout main
   git merge feature/day-N-task
   git branch -d feature/day-N-task
   
   # Document daily progress
   git commit -m "docs: update progress for Day N - current F1: X.XX"
   ```

### Weekly Milestones

#### Week 1 Target: F1 0.60-0.70
```bash
git checkout -b feature/baseline-pipeline
# Implement PDF/XML processing, basic citation detection
git commit -m "feat(baseline): complete Week 1 pipeline - F1 0.65"
git checkout main && git merge feature/baseline-pipeline
git tag v0.1.0-week1-baseline
```

#### Week 2 Target: F1 0.75-0.80  
```bash
git checkout -b feature/model-training
# Implement SciBERT, feature engineering
git commit -m "feat(model-training): achieve Week 2 target - F1 0.78"
git checkout main && git merge feature/model-training
git tag v0.2.0-week2-models
```

#### Week 3 Target: F1 0.82-0.85
```bash
git checkout -b feature/ensemble-optimization  
# Implement ensemble, optimization
git commit -m "feat(ensemble): achieve Week 3 target - F1 0.84"
git checkout main && git merge feature/ensemble-optimization
git tag v0.3.0-week3-ensemble
```

#### Week 4 Target: F1 ≥ 0.85
```bash
git checkout -b feature/production-ready
# Final optimization, edge cases, submission prep
git commit -m "feat(production): competition ready - F1 0.86"
git checkout main && git merge feature/production-ready  
git tag v1.0.0-submission
```

## File Tracking Strategy

### Always Track
- Source code: `*.py`, `*.ipynb`
- Configuration: `*.json`, `*.yaml`, `*.toml`
- Documentation: `*.md`, competition docs
- Scripts: model loading, testing, validation utilities
- Model metadata: `model_metadata.json`, `metadata.json`

### Never Track  
- Large model files: `*.bin`, `*.safetensors` (use Git LFS if needed)
- Cache directories: `cache/`, `__pycache__/`
- Data files: `*.csv`, `*.pdf`, `*.xml` (competition data)
- Temporary files: `*.tmp`, `logs/`, `outputs/`
- IDE files: `.vscode/`, `.idea/`

### Git LFS for Large Files (If Needed)
```bash
# Only if model files must be tracked
git lfs track "datasets/models/**/*.bin"
git lfs track "datasets/models/**/*.safetensors"
git add .gitattributes
```

## Emergency Procedures

### Rollback Failed Experiment
```bash
# If experiment destroys performance
git reset --hard HEAD~1  # Undo last commit
git push --force-with-lease  # If team repo

# Or create hotfix
git checkout -b hotfix/performance-regression
git revert <bad-commit-hash>
git checkout main && git merge hotfix/performance-regression
```

### Memory/Speed Constraint Violation
```bash
git checkout -b hotfix/constraint-violation
# Implement optimization
git commit -m "fix(optimization): resolve memory constraint <16GB"
git checkout main && git merge hotfix/constraint-violation
```

### Submission Day (Day 30)
```bash
# Final validation
python scripts/final_validation.py
git add submission.csv submission_notebook.ipynb
git commit -m "feat(submission): final Kaggle submission - F1 0.86+"
git tag v1.0.0-final-submission
```

## Best Practices

### Competition-Specific Guidelines
1. **Performance First**: Every commit should maintain or improve F1 score
2. **Constraint Awareness**: Always validate memory (<16GB) and speed (<12s/doc)
3. **Reproducibility**: Ensure offline execution works for all commits
4. **Documentation**: Update performance metrics in commit messages
5. **Recovery**: Never commit without testing on validation set

### Code Quality
1. **Atomic Commits**: One logical change per commit
2. **Clear Messages**: Include performance impact when relevant
3. **Test Coverage**: Validate constraints before committing
4. **Clean History**: Use interactive rebase for feature branches if needed

### Agent Collaboration
1. **Agent Tags**: Tag commits with responsible agent when relevant
2. **Performance Attribution**: Credit F1 improvements to specific agents
3. **Handoff Documentation**: Clear commit messages for agent transitions

This workflow ensures efficient development while maintaining competition focus on achieving F1 ≥ 0.85 within the 30-day timeline and Kaggle constraints.