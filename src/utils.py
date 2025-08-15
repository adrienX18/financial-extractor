import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import random


def create_mixed_csv():
    """
    Creates a CSV file with stock data from the ten largest US equities
    and adds non-financial data columns.
    """
    
    # Define the ten largest US equities by market cap (as of recent data)
    # Using major companies: AAPL, MSFT, GOOGL, AMZN, NVDA, META, BRK-B, TSLA, UNH, JNJ
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'BRK-B', 'TSLA', 'UNH', 'JNJ']
    
    # Calculate date range (last 12 months, end of each month)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    # Generate end-of-month dates for the past 12 months
    monthly_dates = []
    current_date = start_date.replace(day=1)
    
    while current_date <= end_date:
        # Get the last day of the current month
        if current_date.month == 12:
            next_month = current_date.replace(year=current_date.year + 1, month=1, day=1)
        else:
            next_month = current_date.replace(month=current_date.month + 1, day=1)
        
        last_day = next_month - timedelta(days=1)
        monthly_dates.append(last_day)
        current_date = next_month
    
    # Filter dates to only include the past 12 months
    monthly_dates = [date for date in monthly_dates if date <= end_date][-12:]
    
    all_data = []
    
    for ticker in tickers:
        try:
            # Get stock data for the ticker
            stock = yf.Ticker(ticker)
            hist = stock.history(start=start_date, end=end_date)
            
            # Get company info for additional data
            info = stock.info
            company_name = info.get('longName', ticker)
            sector = info.get('sector', 'Unknown')
            industry = info.get('industry', 'Unknown')
            
            for date in monthly_dates:
                # Find the closest available date in the historical data
                available_dates = hist.index
                if len(available_dates) == 0:
                    continue
                
                # Find the closest date (before or equal to the target date)
                closest_date = None
                for available_date in available_dates:
                    if available_date.date() <= date.date():
                        closest_date = available_date
                    else:
                        break
                
                if closest_date is None:
                    continue
                
                # Get stock data for the closest date
                row_data = hist.loc[closest_date]
                
                # Create data row with only closing price (rounded to cents)
                data_row = {
                    'Date': closest_date.strftime('%Y-%m-%d'),
                    'Ticker': ticker,
                    'Company_Name': company_name,
                    'Sector': sector,
                    'Industry': industry,
                    'Close': round(row_data['Close'], 2),  # Rounded to cents
                }
                
                # Add finacial and non-financial data columns
                data_row.update({
                    'SF_Weather_Temp_F': round(random.uniform(50, 75), 1),  # Random SF temperature
                    'SF_Weather_Condition': random.choice(['Sunny', 'Cloudy', 'Foggy', 'Rainy', 'Partly Cloudy']),
                    'SF_Humidity_Percent': random.randint(40, 85),
                    'SF_Wind_Speed_MPH': round(random.uniform(5, 25), 1),
                    'US_Unemployment_Rate': round(random.uniform(3.5, 6.0), 1),
                    'US_GDP_Growth_Percent': round(random.uniform(-2.0, 4.0), 1),
                    'US_Inflation_Rate': round(random.uniform(1.5, 8.0), 1),
                    'Global_Oil_Price_USD': round(random.uniform(60, 120), 2),
                    'Bitcoin_Price_USD': round(random.uniform(20000, 70000), 2),
                    'Tech_Sentiment_Score': round(random.uniform(0, 100), 1),  # 0-100 sentiment score
                    'Market_Volatility_Index': round(random.uniform(10, 40), 1),
                    'Social_Media_Mentions': random.randint(1000, 50000),
                    'News_Sentiment': random.choice(['Positive', 'Neutral', 'Negative']),
                    'Earnings_Season': random.choice(['Q1', 'Q2', 'Q3', 'Q4']),
                    'Federal_Reserve_Meeting': random.choice(['Yes', 'No']),
                    'Holiday_Season': random.choice(['Yes', 'No']),
                    'Election_Year': random.choice(['Yes', 'No']),
                    'Pandemic_Impact_Score': round(random.uniform(0, 10), 1),  # 0-10 impact score
                    'Supply_Chain_Disruption': random.choice(['Low', 'Medium', 'High']),
                })
                
                all_data.append(data_row)
                
        except Exception as e:
            print(f"Error processing {ticker}: {str(e)}")
            continue
    
    # Create DataFrame
    df = pd.DataFrame(all_data)
    
    # Ensure datasets directory exists
    os.makedirs('datasets', exist_ok=True)
    
    # Save to CSV
    output_file = 'datasets/mixed_financial_data.csv'
    df.to_csv(output_file, index=False)
    
    print(f"CSV file created successfully: {output_file}")
    print(f"Total records: {len(df)}")
    print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"Companies included: {df['Ticker'].nunique()}")
    
    return output_file


if __name__ == "__main__":
    create_mixed_csv()
