import requests
from datetime import datetime
import wikipedia
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class HistoricalDataCollector:
    def __init__(self):
        self.calendarific_api_key = os.getenv("CALENDARIFIC_API_KEY")
    

    def get_wikipedia_events(self, month, day):
        """
        Fetch historical events from Wikipedia using the MediaWiki API.
        """
        try:
            # Format the date for Wikipedia page title
            date = datetime(2000, month, day)  # Year doesn't matter
            page_title = date.strftime("%B_%d")  # Format: "March_15"
            
            # Use wikipedia library to get the page
            page = wikipedia.page(page_title)
            events = []
            
            # Debug print
            print(f"Debug: Fetching page for {page_title}")
            
            # Track if we're in the Events section
            in_events_section = False
            content_lines = page.content.split('\n')
            
            # Debug print sections
            print("\nDebug: Page sections:")
            for line in content_lines[:20]:  # Print first 20 lines to see structure
                print(f"Line: {line}")
            
            for line in content_lines:
                # Check for section headers more flexibly
                if "Events" in line and ("==" in line or line.strip() == "Events"):
                    in_events_section = True
                    print("Debug: Found Events section")
                    continue
                elif any(header in line for header in ["== Births ==", "== Deaths ==", "== Holidays"]):
                    in_events_section = False
                    continue
                
                # Only process lines in the Events section that look like events
                if in_events_section and ('–' in line or '−' in line or ':' in line):
                    try:
                        # Handle different date separators
                        if '–' in line:
                            parts = line.split('–', 1)
                        elif '−' in line:
                            parts = line.split('−', 1)
                        elif ':' in line:
                            parts = line.split(':', 1)
                        else:
                            continue
                            
                        if len(parts) == 2:
                            year = parts[0].strip('* []')
                            description = parts[1].strip()
                            
                            # Filter for more interesting events (keywords)
                            interesting_keywords = [
                                "war", "battle", "revolution", "discovered", "invented",
                                "founded", "established", "declared", "first", "launched",
                                "created", "published", "released", "opened", "completed",
                                "began", "ended", "signed", "defeated", "victory",
                                "independence", "introduced", "elected", "crowned",
                                "discovery", "invention", "breakthrough"
                            ]
                            
                            # Debug print potential events
                            print(f"Debug: Potential event - Year: {year}, Desc: {description[:50]}...")
                            
                            if any(keyword in description.lower() for keyword in interesting_keywords):
                                events.append({
                                    "month": month,
                                    "day": day,
                                    "year": year,
                                    "description": description,
                                    "source": "Wikipedia"
                                })
                                print(f"Debug: Added event - {year}: {description[:50]}...")
                    except Exception as e:
                        print(f"Debug: Error parsing line: {str(e)}")
                        continue
            
            print(f"Debug: Found {len(events)} Wikipedia events")
            return events
            
        except Exception as e:
            print(f"Debug: Wikipedia error - {str(e)}")
            return []


    def get_history_dot_com_events(self, month, day):
        """
        Fetch historical events from History.com
        """
        try:
            # Format date for History.com URL
            date = datetime(2000, month, day)
            formatted_date = date.strftime("%B-%d").lower()  # e.g., "february-26"
            url = f"https://www.history.com/this-day-in-history"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            events = []
            
            # Find all article elements with the correct class
            articles = soup.find_all('div', class_='m-card--content')
            
            print(f"Debug: Found {len(articles)} articles on the page")
            
            for article in articles:
                try:
                    # Find the year element (might be in different formats)
                    year_elem = article.find(['span', 'div'], class_=['day-year', 'year'])
                    title_elem = article.find(['h2', 'h3'])
                    
                    if year_elem and title_elem:
                        year = year_elem.text.strip()
                        description = title_elem.text.strip()
                        
                        # Add some debug printing
                        print(f"Debug: Found event - Year: {year}, Description: {description[:50]}...")
                        
                        events.append({
                            "month": month,
                            "day": day,
                            "year": year,
                            "description": description,
                            "source": "History.com"
                        })
                except Exception as e:
                    print(f"Debug: Error parsing article - {str(e)}")
                    continue
                
            print(f"Debug: Found {len(events)} History.com events")
            return events
            
        except Exception as e:
            print(f"Debug: History.com error - {str(e)}")
            return []


    def get_calendarific_events(self, month, day):
        """
        Fetch historical events from Calendarific API
        """
        try:
            url = "https://api.calendarific.com/v2/holidays"
            params = {
                "api_key": self.calendarific_api_key,
                "country": "US",
                "year": datetime.now().year,
                "month": month,
                "day": day,
                "type": "national,observance,historical"
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            events = []
            for holiday in data.get('response', {}).get('holidays', []):
                events.append({
                    "month": month,
                    "day": day,
                    "year": holiday.get('date', {}).get('year', datetime.now().year),
                    "description": holiday.get('description', ''),
                    "source": "Calendarific"
                })
            
            print(f"Debug: Found {len(events)} Calendarific events")
            return events
            
        except Exception as e:
            print(f"Debug: Calendarific error - {str(e)}")
            return [] 