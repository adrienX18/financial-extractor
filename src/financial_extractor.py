import pandas as pd
import os
from openai import OpenAI
from pathlib import Path
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the configs directory to the path to import prompts
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'configs'))
from prompts import CSV_RETRIEVAL_PROMPT


class FinancialExtractor:
    def __init__(self, api_key=None):
        """
        Initialize the FinancialExtractor with OpenAI client.
        
        Args:
            api_key (str): OpenAI API key. If None, will use environment variable OPENAI_API_KEY
        """
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
    def load_dataset(self, dataset_name):
        """
        Load a dataset from the datasets folder.
        
        Args:
            dataset_name (str): Name of the CSV file (with or without .csv extension)
            
        Returns:
            pandas.DataFrame: Loaded dataset
        """
        # Ensure .csv extension
        if not dataset_name.endswith('.csv'):
            dataset_name += '.csv'
            
        dataset_path = Path(__file__).parent.parent / 'datasets' / dataset_name
        
        if not dataset_path.exists():
            raise FileNotFoundError(f"Dataset not found: {dataset_path}")
            
        return pd.read_csv(dataset_path)
    
    def extract_financial_facts(self, df, model="gpt-4.1"):
        """
        Extract financial facts from the dataset using OpenAI.
        
        Args:
            df (pandas.DataFrame): The dataset to analyze
            model (str): OpenAI model to use
            
        Returns:
            str: Extracted financial facts in markdown format
        """
        # Convert DataFrame to string representation
        data_str = df.to_string(index=False)
        
        # Create the full prompt
        full_prompt = CSV_RETRIEVAL_PROMPT + "\n" + data_str
        
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a precise financial fact extractor. Extract only factual financial information from the provided data."
                    },
                    {
                        "role": "user",
                        "content": full_prompt
                    }
                ],
                temperature=0.1,  # Low temperature for more consistent, factual output
                max_tokens=20000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error calling OpenAI API: {e}")
            return f"Error extracting financial facts: {e}"
    
    def save_markdown(self, content, output_name):
        """
        Save the extracted facts as a markdown file.
        
        Args:
            content (str): The markdown content to save
            output_name (str): Name for the output file (with or without .md extension)
        """
        # Ensure .md extension
        if not output_name.endswith('.md'):
            output_name += '.md'
            
        # Create processed_datasets directory if it doesn't exist
        output_dir = Path(__file__).parent.parent / 'processed_datasets'
        output_dir.mkdir(exist_ok=True)
        
        output_path = output_dir / output_name
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print(f"Financial facts saved to: {output_path}")
    
    def process_dataset(self, dataset_name, model="gpt-4.1"):
        """
        Complete pipeline: load dataset, extract facts, and save as markdown.
        
        Args:
            dataset_name (str): Name of the CSV file to process
            model (str): OpenAI model to use
        """
        print(f"Processing dataset: {dataset_name}")
        
        # Load dataset
        df = self.load_dataset(dataset_name)
        print(f"Loaded dataset with {len(df)} rows and {len(df.columns)} columns")
        
        # Extract financial facts
        print("Extracting financial facts...")
        facts = self.extract_financial_facts(df, model)
        
        # Save as markdown
        output_name = dataset_name.replace('.csv', '') if dataset_name.endswith('.csv') else dataset_name
        self.save_markdown(facts, output_name)
        
        return facts


def main():
    """
    Main function to run the financial extractor.
    """
    # Check if OPENAI_API_KEY is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY environment variable not set.")
        print("Please set your OpenAI API key in the .env file or as an environment variable.")
        return
    
    # Initialize extractor
    extractor = FinancialExtractor()
    
    # Process the mixed financial data
    dataset_name = "mixed_financial_data.csv"
    
    try:
        facts = extractor.process_dataset(dataset_name)
        print("\nExtraction completed successfully!")
        print("\nExtracted facts preview:")
        print("-" * 50)
        print(facts[:500] + "..." if len(facts) > 500 else facts)
        
    except Exception as e:
        print(f"Error processing dataset: {e}")


if __name__ == "__main__":
    main()
