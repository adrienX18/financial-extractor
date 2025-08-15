# Financial Extractor

**POC for a friend** - A Python tool that extracts financial facts from CSV datasets using OpenAI's GPT models.

## Goal

The goal was to extract financial information (and only financial information) from tabular data and save it as a list of facts in markdown format, so it can be used on top of [mem0](https://mem0.ai).

## Features

- Loads CSV datasets from the `datasets/` folder
- Uses OpenAI GPT-4.1 to extract financial facts only
- Saves extracted facts as markdown files in `processed_datasets/`
- Configurable prompts for different extraction needs
- Easy to extend for different datasets

## Setup

1. **Install dependencies** (already done with uv):
   ```bash
   uv sync
   ```

2. **Set up your OpenAI API key**:
   - Edit the `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key
   - Or set the environment variable: `export OPENAI_API_KEY=your_key_here`

## Usage

### Basic Usage

Run the financial extractor on the default dataset:

```bash
python3 src/financial_extractor.py
```

### Programmatic Usage

```python
from src.financial_extractor import FinancialExtractor

# Initialize the extractor
extractor = FinancialExtractor()

# Process a specific dataset
facts = extractor.process_dataset("your_dataset.csv")
```

### Testing

Run the test script to verify everything works:

```bash
python3 src/test_extractor.py
```

## Project Structure

```
financial-extractor/
├── src/
│   ├── __init__.py
│   ├── utils.py              # CSV generation utilities
│   ├── financial_extractor.py # Main extraction logic
│   └── test_extractor.py     # Test script
├── configs/
│   └── prompts.py            # Extraction prompts
├── datasets/
│   └── mixed_financial_data.csv # Sample dataset
├── processed_datasets/
│   └── mixed_financial_data.md  # Extracted facts
├── .env                      # Environment variables
├── .gitignore               # Git ignore rules
├── pyproject.toml           # Project configuration
└── README.md               # This file
```

## Dataset Format

The extractor expects CSV files with:
- Financial data (stock prices, company info, etc.)
- Non-financial data (weather, economic indicators, etc.)
- Date columns for time-based analysis

Future work: make it work for other common tabular formats.

## Customization

### Adding New Datasets

1. Place your CSV file in the `datasets/` folder
2. Run: `python3 src/financial_extractor.py` (modify the dataset name in the script)

### Modifying Prompts

Edit `configs/prompts.py` to customize the extraction prompt for your specific needs.


## Dependencies

- `openai` - OpenAI API client
- `pandas` - Data manipulation
- `yfinance` - Stock data retrieval
- `python-dotenv` - Environment variable loading
