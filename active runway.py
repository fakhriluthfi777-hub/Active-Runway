import re
from typing import List, Optional, Tuple

class MetarProcessor:
    def __init__(self):
        self.runways = []
        self.metar_data = ""
        
    def add_runway(self, runway: str):
        """Add a runway to the airport configuration"""
        self.runways.append(runway)
        
    def set_metar(self, metar: str):
        """Set the METAR data to analyze"""
        self.metar_data = metar.upper()
        
    def extract_wind_direction(self) -> Optional[int]:
        """Extract wind direction from METAR data"""

        wind_pattern = re.compile(r'(\d{3}|VRB)(\d{2,3})G?(\d{2,3})?KT')
        match = wind_pattern.search(self.metar_data)
        
        if not match:
            return None
            
        wind_dir = match.group(1)
        if wind_dir == "VRB":  
            return None
            
        return int(wind_dir)
        
    def determine_active_runways(self) -> List[str]:
        """Determine active runways based on wind direction"""
        wind_dir = self.extract_wind_direction()
        if wind_dir is None:
            return ["Unable to determine active runway - variable winds"]
            
        if not self.runways:
            return ["No runways configured for this airport"]
            
        
        best_runways = []
        min_diff = 360  
        
        for runway in self.runways:
            try:
                runway_num = int(runway[:2]) * 10  
                diff = abs((wind_dir - runway_num + 180) % 360 - 180)
                
                if diff < min_diff:
                    min_diff = diff
                    best_runways = [runway]
                elif diff == min_diff:
                    best_runways.append(runway)
            except ValueError:
                continue
                
        return best_runways
        
    def get_runway_choice(self, best_runways: List[str]) -> str:
        """Handle cases where multiple runways might be equally suitable"""
        if len(best_runways) == 1:
            return best_runways[0]
            
       
        return max(best_runways)  


def main():
    print("METAR Reader and Active Runway Determiner")
    print("-----------------------------------------\n")
    
    processor = MetarProcessor()
    
    
    airport = input("Enter airport ICAO code (WIII, WAWW): ").strip().upper()
    runways_input = input(f"Enter runways for {airport} (comma separated,06L,06R,24L,24R): ").strip()
    runways = [r.strip() for r in runways_input.split(",") if r.strip()]
    
    for runway in runways:
        processor.add_runway(runway)
    
    
    print("\nEnter METAR data:")
    metar = input("> ").strip()
    
    if not metar:
        metar = "WIII 120800Z 09010KT 9999 FEW020 SCT100 28/23 Q1012 NOSIG"
        print(f"> Using example METAR: {metar}")
    
    processor.set_metar(metar)
    
    
    active_runways = processor.determine_active_runways()
    
    print("\nResults:")
    print(f"Airport: {airport}")
    print(f"METAR: {metar}")
    
    wind_dir = processor.extract_wind_direction()
    if wind_dir:
        print(f"Wind Direction: {wind_dir}°")
    else:
        print("Wind Direction: Variable or not available")
    
    if len(active_runways) == 1:
        print(f"Active Runway: {active_runways[0]}")
    elif len(active_runways) > 1:
        chosen = processor.get_runway_choice(active_runways)
        print(f"Possible Active Runways: {', '.join(active_runways)}")
        print(f"Most Likely Active Runway: {chosen}")
    else:
        print("Could not determine active runway")


if __name__ == "__main__":
    main()