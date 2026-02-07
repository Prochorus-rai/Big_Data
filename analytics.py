import sqlite3
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

def run_predictive_analytics():
    # 1. Load data from the SQL database we created
    conn = sqlite3.connect('transport_data.db')
    df = pd.read_sql_query("SELECT * FROM Journeys", conn)
    conn.close()

    # 2. Feature Engineering: Extract 'Hour' from 'Departure' time
    df['Hour'] = df['Departure'].apply(lambda x: int(x.split(':')[0]) + int(x.split(':')[1])/60)

    # 3. Simulate 'Historical Delay' data for Machine Learning
    # Here, we create a pattern: More delay during Rush Hour (8am and 5pm)
    np.random.seed(42)
    df['Actual_Delay'] = 2 + 10 * np.sin((df['Hour'] - 7) * np.pi / 12) + np.random.normal(0, 2, len(df))
    df['Actual_Delay'] = df['Actual_Delay'].clip(lower=0) # No negative delays

    # 4. Machine Learning: Linear Regression (Requirement 3 & B4)
    X = df[['Hour']] # Feature
    y = df['Actual_Delay'] # Target
    
    model = LinearRegression()
    model.fit(X, y)
    
    df['Predicted_Delay'] = model.predict(X)

    print("--- Analytics Complete ---")
    print(df[['Departure', 'Actual_Delay', 'Predicted_Delay']].head())

    # 5. Visualization
    plt.figure(figsize=(10,6))
    plt.scatter(df['Hour'], df['Actual_Delay'], color='blue', label='Actual (Simulated)')
    plt.plot(df['Hour'], df['Predicted_Delay'], color='red', linewidth=2, label='ML Prediction')
    plt.title('Bus Delay Prediction Model')
    plt.xlabel('Hour of the Day')
    plt.ylabel('Delay (Minutes)')
    plt.legend()
    plt.savefig('delay_prediction.png') # Saves chart as an image file for Streamlit display
    print("\n✅ Chart saved as delay_prediction.png")
    
    return df

if __name__ == "__main__":
    run_predictive_analytics()