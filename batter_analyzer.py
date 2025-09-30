import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import logging
from config import MIN_BALLS_FACED, BATTER_AVERAGE_THRESHOLD, BATTER_STRIKE_RATE_THRESHOLD

logger = logging.getLogger(__name__)

class BatterAnalyzer:
    def __init__(self, data: pd.DataFrame):
        self.data = data
        self.player_name = data['bat'].iloc[0] if not data.empty else None
    
    def get_basic_stats(self) -> Dict:
        """Calculate basic batting statistics"""
        if self.data.empty:
            return {}
        
        total_runs = self.data['score'].sum()
        total_balls = len(self.data)
        dismissals = self.data['out'].sum()
        
        # Calculate average
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        
        # Calculate strike rate
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        # Calculate boundaries
        fours = len(self.data[self.data['score'] == 4])
        sixes = len(self.data[self.data['score'] == 6])
        
        return {
            'total_runs': total_runs,
            'total_balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2),
            'fours': fours,
            'sixes': sixes,
            'boundary_percentage': round((fours + sixes) / total_balls * 100, 2) if total_balls > 0 else 0
        }
    
    def analyze_by_conditions(self) -> Dict:
        """Analyze performance by different conditions"""
        if self.data.empty:
            return {}
        
        conditions_analysis = {}
        
        # Analyze by venue
        conditions_analysis['venue'] = self._analyze_by_venue()
        
        # Analyze by bowling style
        conditions_analysis['bowling_style'] = self._analyze_by_bowling_style()
        
        # Analyze by match situation (innings)
        conditions_analysis['innings'] = self._analyze_by_innings()
        
        # Analyze by day/night
        conditions_analysis['day_night'] = self._analyze_by_day_night()
        
        # Analyze by competition
        conditions_analysis['competition'] = self._analyze_by_competition()
        
        # Analyze by country
        conditions_analysis['country'] = self._analyze_by_country()
        
        return conditions_analysis
    
    def _analyze_by_venue(self) -> Dict:
        """Analyze performance by venue"""
        venue_stats = {}
        venues = self.data['ground'].unique()
        
        for venue in venues:
            if pd.isna(venue):
                continue
                
            venue_data = self.data[self.data['ground'] == venue]
            if len(venue_data) < MIN_BALLS_FACED:
                continue
                
            stats = self._calculate_venue_stats(venue_data)
            venue_stats[venue] = stats
        
        return venue_stats
    
    def _analyze_by_bowling_style(self) -> Dict:
        """Analyze performance against different bowling styles"""
        bowling_stats = {}
        bowling_styles = self.data['bowl_style'].unique()
        
        for style in bowling_styles:
            if pd.isna(style):
                continue
                
            style_data = self.data[self.data['bowl_style'] == style]
            if len(style_data) < MIN_BALLS_FACED:
                continue
                
            stats = self._calculate_bowling_style_stats(style_data)
            bowling_stats[style] = stats
        
        return bowling_stats
    
    def _analyze_by_innings(self) -> Dict:
        """Analyze performance by innings"""
        innings_stats = {}
        
        for inns in [1, 2]:
            inns_data = self.data[self.data['inns'] == inns]
            if len(inns_data) < MIN_BALLS_FACED:
                continue
                
            stats = self._calculate_innings_stats(inns_data)
            innings_stats[f'Innings_{inns}'] = stats
        
        return innings_stats
    
    def _analyze_by_day_night(self) -> Dict:
        """Analyze performance in day vs night matches"""
        day_night_stats = {}
        
        for condition in ['Day', 'Night']:
            condition_data = self.data[self.data['daynight'] == condition]
            if len(condition_data) < MIN_BALLS_FACED:
                continue
                
            stats = self._calculate_day_night_stats(condition_data)
            day_night_stats[condition] = stats
        
        return day_night_stats
    
    def _analyze_by_competition(self) -> Dict:
        """Analyze performance by competition"""
        competition_stats = {}
        competitions = self.data['competition'].unique()
        
        for comp in competitions:
            if pd.isna(comp):
                continue
                
            comp_data = self.data[self.data['competition'] == comp]
            if len(comp_data) < MIN_BALLS_FACED:
                continue
                
            stats = self._calculate_competition_stats(comp_data)
            competition_stats[comp] = stats
        
        return competition_stats
    
    def _analyze_by_country(self) -> Dict:
        """Analyze performance by country"""
        country_stats = {}
        countries = self.data['country'].unique()
        
        for country in countries:
            if pd.isna(country):
                continue
                
            country_data = self.data[self.data['country'] == country]
            if len(country_data) < MIN_BALLS_FACED:
                continue
                
            stats = self._calculate_country_stats(country_data)
            country_stats[country] = stats
        
        return country_stats
    
    def _calculate_venue_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for a specific venue"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        dismissals = data['out'].sum()
        
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'runs': total_runs,
            'balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_bowling_style_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics against specific bowling style"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        dismissals = data['out'].sum()
        
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        # Calculate boundary percentage
        fours = len(data[data['score'] == 4])
        sixes = len(data[data['score'] == 6])
        boundary_percentage = (fours + sixes) / total_balls * 100 if total_balls > 0 else 0
        
        return {
            'runs': total_runs,
            'balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2),
            'boundary_percentage': round(boundary_percentage, 2)
        }
    
    def _calculate_innings_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific innings"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        dismissals = data['out'].sum()
        
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'runs': total_runs,
            'balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_day_night_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for day/night matches"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        dismissals = data['out'].sum()
        
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'runs': total_runs,
            'balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_competition_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific competition"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        dismissals = data['out'].sum()
        
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'runs': total_runs,
            'balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_country_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific country"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        dismissals = data['out'].sum()
        
        average = total_runs / dismissals if dismissals > 0 else float('inf')
        strike_rate = (total_runs / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'runs': total_runs,
            'balls': total_balls,
            'dismissals': dismissals,
            'average': round(average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def identify_strengths_weaknesses(self) -> Dict:
        """Identify player strengths and weaknesses"""
        if self.data.empty:
            return {'strengths': [], 'weaknesses': []}
        
        basic_stats = self.get_basic_stats()
        conditions_analysis = self.analyze_by_conditions()
        
        strengths = []
        weaknesses = []
        
        # Analyze overall performance
        if basic_stats['average'] > BATTER_AVERAGE_THRESHOLD:
            strengths.append(f"Strong overall average: {basic_stats['average']}")
        elif basic_stats['average'] < 20:
            weaknesses.append(f"Low overall average: {basic_stats['average']}")
        
        if basic_stats['strike_rate'] > BATTER_STRIKE_RATE_THRESHOLD:
            strengths.append(f"High strike rate: {basic_stats['strike_rate']}")
        elif basic_stats['strike_rate'] < 80:
            weaknesses.append(f"Low strike rate: {basic_stats['strike_rate']}")
        
        # Analyze by conditions
        for condition_type, condition_data in conditions_analysis.items():
            for condition, stats in condition_data.items():
                if stats['average'] > basic_stats['average'] * 1.2:
                    strengths.append(f"Strong against {condition_type}: {condition} (Avg: {stats['average']})")
                elif stats['average'] < basic_stats['average'] * 0.8:
                    weaknesses.append(f"Weak against {condition_type}: {condition} (Avg: {stats['average']})")
                
                if stats['strike_rate'] > basic_stats['strike_rate'] * 1.2:
                    strengths.append(f"High strike rate against {condition_type}: {condition} (SR: {stats['strike_rate']})")
                elif stats['strike_rate'] < basic_stats['strike_rate'] * 0.8:
                    weaknesses.append(f"Low strike rate against {condition_type}: {condition} (SR: {stats['strike_rate']})")
        
        return {
            'strengths': strengths,
            'weaknesses': weaknesses
        }
    
    def get_recommendations(self) -> List[str]:
        """Generate recommendations based on analysis"""
        recommendations = []
        strengths_weaknesses = self.identify_strengths_weaknesses()
        
        for weakness in strengths_weaknesses['weaknesses']:
            if 'Low strike rate' in weakness:
                recommendations.append("Focus on improving strike rate through better shot selection and timing")
            elif 'Low average' in weakness:
                recommendations.append("Work on consistency and building longer innings")
            elif 'Weak against' in weakness:
                recommendations.append(f"Practice more against the specific condition mentioned in: {weakness}")
        
        return recommendations
