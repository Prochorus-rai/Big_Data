import pandas as pd
import xml.etree.ElementTree as ET
import sqlite3

def process_clarkes_data(xml_file):
    ns = {'txc': 'http://www.transxchange.org.uk/'}
    
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
        
        stops = []
        for stop in root.findall('.//txc:AnnotatedStopPointRef', ns):
            stops.append({
                'Stop_ID': stop.find('txc:StopPointRef', ns).text,
                'Stop_Name': stop.find('txc:CommonName', ns).text
            })
        
        journeys = []
        for vj in root.findall('.//txc:VehicleJourney', ns):
            journeys.append({
                'Journey_ID': vj.find('txc:VehicleJourneyCode', ns).text,
                'Departure': vj.find('txc:DepartureTime', ns).text,
                'Line': vj.find('txc:LineRef', ns).text
            })
            
        df_stops = pd.DataFrame(stops)
        df_journeys = pd.DataFrame(journeys)


        # This creates a database file
        conn = sqlite3.connect('transport_data.db')
        
        # Save tables to SQL
        df_stops.to_sql('Stops', conn, if_exists='replace', index=False)
        df_journeys.to_sql('Journeys', conn, if_exists='replace', index=False)
        
        conn.close()
        print("\n✅ Success: Data saved to SQL database (transport_data.db)")
        
        return df_stops, df_journeys

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    process_clarkes_data('Clarkes of London UWL 2023-11-18 13-22 (1).xml')