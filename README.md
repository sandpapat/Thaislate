# Thai-English Grammar Learning Tool

MSc Dissertation Project in Computer Science with Speech and Language Processing

## Overview

A Flask-based web application implementing a comprehensive NLP pipeline for Thai-to-English translation with grammatical tense classification and educational explanations. The system employs state-of-the-art language models to provide accurate translations, tense analysis, and contextual grammar guidance for Thai language learners.

## Features

- **Thai-to-English Translation**: Leveraging Typhoon Translate 4B model
- **Tense Classification**: Hierarchical classification using XLM-RoBERTa
- **Grammar Explanations**: Educational content generation using Typhoon 2.1
- **Fragment Detection**: Intelligent handling of incomplete sentences
- **User Management**: Pseudocode-based authentication system
- **Performance Monitoring**: Real-time system analytics and metrics
- **Responsive Design**: Mobile-optimized interface with dark mode support

## Architecture

### Core Components

- **NLP Pipeline** (`src/core/nlp_pipeline.py`)
  - Translation, classification, and explanation generation
  - Fragment detection and educational handling
  - Thread-safe model inference

- **Web Application** (`src/web/`)
  - Flask blueprint architecture
  - RESTful API endpoints
  - Session management

- **Database Models** (`src/core/database_models.py`)
  - User authentication
  - Performance tracking
  - Rating system

## Installation

### Requirements

- Python 3.8+
- 8GB RAM minimum (16GB recommended)
- 10GB disk space for models

### Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Download required models:
   ```bash
   python scripts/initialization/setup_models.py
   ```

4. Initialize database:
   ```bash
   python scripts/initialization/init_db.py
   ```

5. Run the application:
   ```bash
   python run.py
   ```

## Project Structure

```
src/                    # Source code
├── core/              # Core business logic
├── web/               # Web layer
├── middleware/        # Middleware components
├── helpers/           # Utility functions
├── templates/         # HTML templates
├── static/            # CSS and JavaScript
└── i18n/             # Internationalization

configuration/         # Application configuration
deployment/           # Deployment resources
scripts/              # Utility scripts
data/                 # Datasets and evaluation
docs/                 # Documentation
tests/                # Test suite
```

## Performance

### Classification Accuracy
- **Isolated Testing**: 94.7% accuracy on 469 samples
- **Pipeline Testing**: 78% expected accuracy with single-sentence analysis
- **24 Fine-grained Classes**: Comprehensive tense coverage

### System Performance
- Translation: ~2-3 seconds average
- Classification: <1 second
- Explanation Generation: ~2-4 seconds
- Total Pipeline: ~5-8 seconds per request

## Testing

Run tests using:
```bash
python -m pytest tests/
```

## Deployment

For production deployment, see `deployment/guides/` for detailed instructions.

## Technologies

- **Backend**: Flask, SQLAlchemy, Flask-Login
- **ML Models**: XLM-RoBERTa, Typhoon models (GGUF)
- **Frontend**: Bootstrap 5, JavaScript
- **Database**: SQLite (development), PostgreSQL (production)

## License

This project is submitted as part of an MSc dissertation and is for academic purposes.

## Author

Papatchol Thientong
MSc Computer Science with Speech and Language Processing
University of Sheffield
2024-2025