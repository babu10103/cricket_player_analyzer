import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from datetime import datetime
import json
from batter_analyzer import BatterAnalyzer
from bowler_analyzer import BowlerAnalyzer

class ReportGenerator:
    def __init__(self):
        self.report_data = {}
    
    def generate_batter_report(self, analyzer: BatterAnalyzer, player_name: str) -> Dict:
        """Generate comprehensive report for batter"""
        basic_stats = analyzer.get_basic_stats()
        conditions_analysis = analyzer.analyze_by_conditions()
        strengths_weaknesses = analyzer.identify_strengths_weaknesses()
        recommendations = analyzer.get_recommendations()
        
        report = {
            'player_name': player_name,
            'player_type': 'Batter',
            'generated_at': datetime.now().isoformat(),
            'basic_stats': basic_stats,
            'conditions_analysis': conditions_analysis,
            'strengths': strengths_weaknesses['strengths'],
            'weaknesses': strengths_weaknesses['weaknesses'],
            'recommendations': recommendations,
            'summary': self._generate_batter_summary(basic_stats, strengths_weaknesses)
        }
        
        return report
    
    def generate_bowler_report(self, analyzer: BowlerAnalyzer, player_name: str) -> Dict:
        """Generate comprehensive report for bowler"""
        basic_stats = analyzer.get_basic_stats()
        conditions_analysis = analyzer.analyze_by_conditions()
        strengths_weaknesses = analyzer.identify_strengths_weaknesses()
        recommendations = analyzer.get_recommendations()
        
        report = {
            'player_name': player_name,
            'player_type': 'Bowler',
            'generated_at': datetime.now().isoformat(),
            'basic_stats': basic_stats,
            'conditions_analysis': conditions_analysis,
            'strengths': strengths_weaknesses['strengths'],
            'weaknesses': strengths_weaknesses['weaknesses'],
            'recommendations': recommendations,
            'summary': self._generate_bowler_summary(basic_stats, strengths_weaknesses)
        }
        
        return report
    
    def _generate_batter_summary(self, basic_stats: Dict, strengths_weaknesses: Dict) -> str:
        """Generate summary for batter"""
        summary_parts = []
        
        # Overall performance
        if basic_stats.get('average', 0) > 40:
            summary_parts.append(f"{basic_stats['player_name']} is an excellent batter with a strong average of {basic_stats['average']}.")
        elif basic_stats.get('average', 0) > 30:
            summary_parts.append(f"{basic_stats['player_name']} is a solid batter with a decent average of {basic_stats['average']}.")
        else:
            summary_parts.append(f"{basic_stats['player_name']} has room for improvement with an average of {basic_stats['average']}.")
        
        # Strike rate analysis
        if basic_stats.get('strike_rate', 0) > 130:
            summary_parts.append(f"Their strike rate of {basic_stats['strike_rate']} shows excellent attacking ability.")
        elif basic_stats.get('strike_rate', 0) > 100:
            summary_parts.append(f"Their strike rate of {basic_stats['strike_rate']} indicates good balance between attack and defense.")
        else:
            summary_parts.append(f"Their strike rate of {basic_stats['strike_rate']} suggests a more defensive approach.")
        
        # Strengths and weaknesses
        if strengths_weaknesses['strengths']:
            summary_parts.append(f"Key strengths include: {', '.join(strengths_weaknesses['strengths'][:3])}.")
        
        if strengths_weaknesses['weaknesses']:
            summary_parts.append(f"Areas for improvement include: {', '.join(strengths_weaknesses['weaknesses'][:3])}.")
        
        return " ".join(summary_parts)
    
    def _generate_bowler_summary(self, basic_stats: Dict, strengths_weaknesses: Dict) -> str:
        """Generate summary for bowler"""
        summary_parts = []
        
        # Overall performance
        if basic_stats.get('economy', 0) < 6:
            summary_parts.append(f"{basic_stats['player_name']} is an economical bowler with an economy rate of {basic_stats['economy']}.")
        elif basic_stats.get('economy', 0) < 7:
            summary_parts.append(f"{basic_stats['player_name']} has a decent economy rate of {basic_stats['economy']}.")
        else:
            summary_parts.append(f"{basic_stats['player_name']} has a high economy rate of {basic_stats['economy']} and needs improvement.")
        
        # Bowling average analysis
        if basic_stats.get('bowling_average', 0) < 25:
            summary_parts.append(f"Their bowling average of {basic_stats['bowling_average']} shows excellent wicket-taking ability.")
        elif basic_stats.get('bowling_average', 0) < 35:
            summary_parts.append(f"Their bowling average of {basic_stats['bowling_average']} indicates good wicket-taking ability.")
        else:
            summary_parts.append(f"Their bowling average of {basic_stats['bowling_average']} suggests room for improvement in taking wickets.")
        
        # Strengths and weaknesses
        if strengths_weaknesses['strengths']:
            summary_parts.append(f"Key strengths include: {', '.join(strengths_weaknesses['strengths'][:3])}.")
        
        if strengths_weaknesses['weaknesses']:
            summary_parts.append(f"Areas for improvement include: {', '.join(strengths_weaknesses['weaknesses'][:3])}.")
        
        return " ".join(summary_parts)
    
    def generate_comparison_report(self, players_data: List[Dict]) -> Dict:
        """Generate comparison report for multiple players"""
        comparison_report = {
            'generated_at': datetime.now().isoformat(),
            'players': players_data,
            'comparison_summary': self._generate_comparison_summary(players_data)
        }
        
        return comparison_report
    
    def _generate_comparison_summary(self, players_data: List[Dict]) -> str:
        """Generate summary for player comparison"""
        if len(players_data) < 2:
            return "Insufficient data for comparison."
        
        summary_parts = []
        
        # Find best performers
        if all('basic_stats' in player for player in players_data):
            if all('average' in player['basic_stats'] for player in players_data):
                best_average = max(players_data, key=lambda x: x['basic_stats']['average'])
                summary_parts.append(f"{best_average['player_name']} has the best average of {best_average['basic_stats']['average']}.")
            
            if all('strike_rate' in player['basic_stats'] for player in players_data):
                best_strike_rate = max(players_data, key=lambda x: x['basic_stats']['strike_rate'])
                summary_parts.append(f"{best_strike_rate['player_name']} has the highest strike rate of {best_strike_rate['basic_stats']['strike_rate']}.")
        
        return " ".join(summary_parts)
    
    def export_report_to_json(self, report: Dict, filename: str = None) -> str:
        """Export report to JSON file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"cricket_report_{report['player_name']}_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        return filename
    
    def export_report_to_csv(self, report: Dict, filename: str = None) -> str:
        """Export report to CSV file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"cricket_report_{report['player_name']}_{timestamp}.csv"
        
        # Convert report to DataFrame
        df_data = []
        
        # Basic stats
        for key, value in report['basic_stats'].items():
            df_data.append({
                'Category': 'Basic Stats',
                'Metric': key,
                'Value': value
            })
        
        # Strengths
        for strength in report['strengths']:
            df_data.append({
                'Category': 'Strengths',
                'Metric': 'Strength',
                'Value': strength
            })
        
        # Weaknesses
        for weakness in report['weaknesses']:
            df_data.append({
                'Category': 'Weaknesses',
                'Metric': 'Weakness',
                'Value': weakness
            })
        
        # Recommendations
        for i, rec in enumerate(report['recommendations']):
            df_data.append({
                'Category': 'Recommendations',
                'Metric': f'Recommendation_{i+1}',
                'Value': rec
            })
        
        df = pd.DataFrame(df_data)
        df.to_csv(filename, index=False)
        
        return filename
    
    def generate_team_report(self, team_players: List[Dict]) -> Dict:
        """Generate team-level analysis report"""
        team_report = {
            'generated_at': datetime.now().isoformat(),
            'team_analysis': {
                'total_players': len(team_players),
                'batters': len([p for p in team_players if p.get('player_type') == 'Batter']),
                'bowlers': len([p for p in team_players if p.get('player_type') == 'Bowler'])
            },
            'players': team_players,
            'team_summary': self._generate_team_summary(team_players)
        }
        
        return team_report
    
    def _generate_team_summary(self, team_players: List[Dict]) -> str:
        """Generate team summary"""
        summary_parts = []
        
        batters = [p for p in team_players if p.get('player_type') == 'Batter']
        bowlers = [p for p in team_players if p.get('player_type') == 'Bowler']
        
        summary_parts.append(f"The team consists of {len(batters)} batters and {len(bowlers)} bowlers.")
        
        if batters:
            best_batter = max(batters, key=lambda x: x.get('basic_stats', {}).get('average', 0))
            summary_parts.append(f"Best batter: {best_batter['player_name']} (Avg: {best_batter.get('basic_stats', {}).get('average', 0)})")
        
        if bowlers:
            best_bowler = min(bowlers, key=lambda x: x.get('basic_stats', {}).get('economy', float('inf')))
            summary_parts.append(f"Best bowler: {best_bowler['player_name']} (Econ: {best_bowler.get('basic_stats', {}).get('economy', 0)})")
        
        return " ".join(summary_parts)
