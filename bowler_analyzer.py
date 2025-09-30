import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import logging
from config import MIN_OVERS_BOWLED, BOWLER_ECONOMY_THRESHOLD, BOWLER_AVERAGE_THRESHOLD

logger = logging.getLogger(__name__)

class BowlerAnalyzer:
    def __init__(self, data: pd.DataFrame):
        self.data = data
        self.player_name = data['bowl'].iloc[0] if not data.empty else None
    
    def get_basic_stats(self) -> Dict:
        """Calculate basic bowling statistics"""
        if self.data.empty:
            return {}
        
        total_runs_conceded = self.data['score'].sum()
        total_balls = len(self.data)
        wickets = self.data['out'].sum()
        
        # Calculate overs (6 balls = 1 over)
        overs = total_balls / 6
        
        # Calculate economy rate
        economy = (total_runs_conceded / overs) if overs > 0 else 0
        
        # Calculate bowling average
        bowling_average = total_runs_conceded / wickets if wickets > 0 else float('inf')
        
        # Calculate strike rate (balls per wicket)
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        # Calculate dot ball percentage
        dot_balls = len(self.data[self.data['score'] == 0])
        dot_ball_percentage = (dot_balls / total_balls * 100) if total_balls > 0 else 0
        
        # Calculate boundary percentage conceded
        boundaries_conceded = len(self.data[self.data['score'] >= 4])
        boundary_percentage = (boundaries_conceded / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'total_runs_conceded': total_runs_conceded,
            'total_balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2),
            'dot_ball_percentage': round(dot_ball_percentage, 2),
            'boundary_percentage': round(boundary_percentage, 2)
        }
    
    def analyze_by_conditions(self) -> Dict:
        """Analyze performance by different conditions"""
        if self.data.empty:
            return {}
        
        conditions_analysis = {}
        
        # Analyze by venue
        conditions_analysis['venue'] = self._analyze_by_venue()
        
        # Analyze by batting hand
        conditions_analysis['batting_hand'] = self._analyze_by_batting_hand()
        
        # Analyze by match situation (innings)
        conditions_analysis['innings'] = self._analyze_by_innings()
        
        # Analyze by day/night
        conditions_analysis['day_night'] = self._analyze_by_day_night()
        
        # Analyze by competition
        conditions_analysis['competition'] = self._analyze_by_competition()
        
        # Analyze by country
        conditions_analysis['country'] = self._analyze_by_country()
        
        # Analyze by bowling kind (pace/spin)
        conditions_analysis['bowling_kind'] = self._analyze_by_bowling_kind()
        
        return conditions_analysis
    
    def _analyze_by_venue(self) -> Dict:
        """Analyze performance by venue"""
        venue_stats = {}
        venues = self.data['ground'].unique()
        
        for venue in venues:
            if pd.isna(venue):
                continue
                
            venue_data = self.data[self.data['ground'] == venue]
            if len(venue_data) < MIN_OVERS_BOWLED * 6:  # Convert overs to balls
                continue
                
            stats = self._calculate_venue_stats(venue_data)
            venue_stats[venue] = stats
        
        return venue_stats
    
    def _analyze_by_batting_hand(self) -> Dict:
        """Analyze performance against different batting hands"""
        batting_hand_stats = {}
        batting_hands = self.data['bat_hand'].unique()
        
        for hand in batting_hands:
            if pd.isna(hand):
                continue
                
            hand_data = self.data[self.data['bat_hand'] == hand]
            if len(hand_data) < MIN_OVERS_BOWLED * 6:
                continue
                
            stats = self._calculate_batting_hand_stats(hand_data)
            batting_hand_stats[hand] = stats
        
        return batting_hand_stats
    
    def _analyze_by_innings(self) -> Dict:
        """Analyze performance by innings"""
        innings_stats = {}
        
        for inns in [1, 2]:
            inns_data = self.data[self.data['inns'] == inns]
            if len(inns_data) < MIN_OVERS_BOWLED * 6:
                continue
                
            stats = self._calculate_innings_stats(inns_data)
            innings_stats[f'Innings_{inns}'] = stats
        
        return innings_stats
    
    def _analyze_by_day_night(self) -> Dict:
        """Analyze performance in day vs night matches"""
        day_night_stats = {}
        
        for condition in ['Day', 'Night']:
            condition_data = self.data[self.data['daynight'] == condition]
            if len(condition_data) < MIN_OVERS_BOWLED * 6:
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
            if len(comp_data) < MIN_OVERS_BOWLED * 6:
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
            if len(country_data) < MIN_OVERS_BOWLED * 6:
                continue
                
            stats = self._calculate_country_stats(country_data)
            country_stats[country] = stats
        
        return country_stats
    
    def _analyze_by_bowling_kind(self) -> Dict:
        """Analyze performance by bowling kind (pace/spin)"""
        bowling_kind_stats = {}
        bowling_kinds = self.data['bowl_kind'].unique()
        
        for kind in bowling_kinds:
            if pd.isna(kind):
                continue
                
            kind_data = self.data[self.data['bowl_kind'] == kind]
            if len(kind_data) < MIN_OVERS_BOWLED * 6:
                continue
                
            stats = self._calculate_bowling_kind_stats(kind_data)
            bowling_kind_stats[kind] = stats
        
        return bowling_kind_stats
    
    def _calculate_venue_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for a specific venue"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_batting_hand_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics against specific batting hand"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        # Calculate dot ball percentage
        dot_balls = len(data[data['score'] == 0])
        dot_ball_percentage = (dot_balls / total_balls * 100) if total_balls > 0 else 0
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2),
            'dot_ball_percentage': round(dot_ball_percentage, 2)
        }
    
    def _calculate_innings_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific innings"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_day_night_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for day/night matches"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_competition_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific competition"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_country_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific country"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
            'strike_rate': round(strike_rate, 2)
        }
    
    def _calculate_bowling_kind_stats(self, data: pd.DataFrame) -> Dict:
        """Calculate statistics for specific bowling kind"""
        total_runs = data['score'].sum()
        total_balls = len(data)
        wickets = data['out'].sum()
        overs = total_balls / 6
        
        economy = (total_runs / overs) if overs > 0 else 0
        bowling_average = total_runs / wickets if wickets > 0 else float('inf')
        strike_rate = total_balls / wickets if wickets > 0 else float('inf')
        
        return {
            'runs_conceded': total_runs,
            'balls': total_balls,
            'overs': round(overs, 1),
            'wickets': wickets,
            'economy': round(economy, 2),
            'bowling_average': round(bowling_average, 2),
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
        if basic_stats['economy'] < BOWLER_ECONOMY_THRESHOLD:
            strengths.append(f"Excellent economy rate: {basic_stats['economy']}")
        elif basic_stats['economy'] > 7.0:
            weaknesses.append(f"High economy rate: {basic_stats['economy']}")
        
        if basic_stats['bowling_average'] < BOWLER_AVERAGE_THRESHOLD:
            strengths.append(f"Good bowling average: {basic_stats['bowling_average']}")
        elif basic_stats['bowling_average'] > 40:
            weaknesses.append(f"High bowling average: {basic_stats['bowling_average']}")
        
        if basic_stats['dot_ball_percentage'] > 50:
            strengths.append(f"High dot ball percentage: {basic_stats['dot_ball_percentage']}%")
        elif basic_stats['dot_ball_percentage'] < 30:
            weaknesses.append(f"Low dot ball percentage: {basic_stats['dot_ball_percentage']}%")
        
        # Analyze by conditions
        for condition_type, condition_data in conditions_analysis.items():
            for condition, stats in condition_data.items():
                if stats['economy'] < basic_stats['economy'] * 0.9:
                    strengths.append(f"Excellent economy against {condition_type}: {condition} (Econ: {stats['economy']})")
                elif stats['economy'] > basic_stats['economy'] * 1.2:
                    weaknesses.append(f"High economy against {condition_type}: {condition} (Econ: {stats['economy']})")
                
                if stats['bowling_average'] < basic_stats['bowling_average'] * 0.8:
                    strengths.append(f"Good bowling average against {condition_type}: {condition} (Avg: {stats['bowling_average']})")
                elif stats['bowling_average'] > basic_stats['bowling_average'] * 1.3:
                    weaknesses.append(f"High bowling average against {condition_type}: {condition} (Avg: {stats['bowling_average']})")
        
        return {
            'strengths': strengths,
            'weaknesses': weaknesses
        }
    
    def get_recommendations(self) -> List[str]:
        """Generate recommendations based on analysis"""
        recommendations = []
        strengths_weaknesses = self.identify_strengths_weaknesses()
        
        for weakness in strengths_weaknesses['weaknesses']:
            if 'High economy' in weakness:
                recommendations.append("Focus on improving line and length to reduce runs conceded")
            elif 'High bowling average' in weakness:
                recommendations.append("Work on developing wicket-taking deliveries and variations")
            elif 'Low dot ball percentage' in weakness:
                recommendations.append("Practice bowling more dot balls to build pressure")
            elif 'High economy against' in weakness:
                recommendations.append(f"Develop specific strategies for the condition mentioned in: {weakness}")
        
        return recommendations
