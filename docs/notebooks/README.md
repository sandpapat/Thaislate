# Experiment Notebooks

This directory contains Jupyter notebooks documenting the development and testing of the Thai-English NLP pipeline components. All experiments were conducted on Google Colab.

## Notebook Descriptions

### 01_prepare_dataset.ipynb
**Dataset Preparation**
- Data collection and preprocessing
- Train/test split creation
- Data formatting for model training
- Label encoding and mapping

### 02_finetune_lora.ipynb
**LoRA Fine-tuning for Tense Classification**
- Low-Rank Adaptation (LoRA) implementation
- Fine-tuning experiments on language models
- Hyperparameter optimization
- Training metrics and evaluation

### 03_lora_test.ipynb
**LoRA Model Testing**
- Inference testing of fine-tuned models
- Performance benchmarking
- Comparison with baseline models
- Error analysis

### 04_bert_classification.ipynb
**BERT-Based Tense Classifier**
- XLM-RoBERTa implementation
- Hierarchical classification (coarse and fine-grained)
- Training on 24 tense categories
- Achieving 94.7% accuracy on test set

### 05_full_hybrid_pipeline_final.ipynb
**Complete Pipeline Integration**
- Integration of all components
- Thai-to-English translation (Typhoon Translate)
- Tense classification (XLM-RoBERTa)
- Grammar explanation generation
- End-to-end testing and evaluation

### 06_hybrid_pipeline_api.ipynb
**API-Based Pipeline Implementation**
- Together AI API integration
- Typhoon 2.1 model for explanations
- Production-ready pipeline setup
- Performance optimization

## Key Findings

- **Translation Quality**: Typhoon Translate 4B provides high-quality Thai-to-English translation
- **Classification Accuracy**: 94.7% on isolated testing, 78% in pipeline testing
- **Explanation Quality**: Typhoon 2.1 generates educationally valuable grammar explanations
- **Pipeline Performance**: ~5-8 seconds total processing time per request

## Requirements

All notebooks were run on Google Colab with:
- GPU runtime (T4 or better)
- High RAM runtime for model loading
- Google Drive for data storage

## Data Files

The notebooks reference datasets stored in:
- `data/evaluation/` - Evaluation metrics
- Model weights (not included in repository due to size)

## Note

These notebooks represent iterative development and experimentation. The final production implementation is in the main application code under `src/`.