import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List
import streamlit as st

class CricketVisualizations:
    def __init__(self):
        self.colors = {
            'primary': '#1f77b4',
            'secondary': '#ff7f0e',
            'success': '#2ca02c',
            'warning': '#d62728',
            'info': '#9467bd'
        }
    
    def create_batter_performance_chart(self, conditions_data: Dict, player_name: str) -> go.Figure:
        """Create performance chart for batter across different conditions"""
        conditions = list(conditions_data.keys())
        averages = [data['average'] for data in conditions_data.values()]
        strike_rates = [data['strike_rate'] for data in conditions_data.values()]
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Batting Average by Condition', 'Strike Rate by Condition'),
            vertical_spacing=0.1
        )
        
        # Average chart
        fig.add_trace(
            go.Bar(
                x=conditions,
                y=averages,
                name='Average',
                marker_color=self.colors['primary'],
                text=averages,
                textposition='auto'
            ),
            row=1, col=1
        )
        
        # Strike rate chart
        fig.add_trace(
            go.Bar(
                x=conditions,
                y=strike_rates,
                name='Strike Rate',
                marker_color=self.colors['secondary'],
                text=strike_rates,
                textposition='auto'
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            title=f'{player_name} - Performance Analysis',
            height=600,
            showlegend=False
        )
        
        return fig
    
    def create_bowler_performance_chart(self, conditions_data: Dict, player_name: str) -> go.Figure:
        """Create performance chart for bowler across different conditions"""
        conditions = list(conditions_data.keys())
        economies = [data['economy'] for data in conditions_data.values()]
        bowling_averages = [data['bowling_average'] for data in conditions_data.values()]
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Economy Rate by Condition', 'Bowling Average by Condition'),
            vertical_spacing=0.1
        )
        
        # Economy chart
        fig.add_trace(
            go.Bar(
                x=conditions,
                y=economies,
                name='Economy',
                marker_color=self.colors['warning'],
                text=economies,
                textposition='auto'
            ),
            row=1, col=1
        )
        
        # Bowling average chart
        fig.add_trace(
            go.Bar(
                x=conditions,
                y=bowling_averages,
                name='Bowling Average',
                marker_color=self.colors['info'],
                text=bowling_averages,
                textposition='auto'
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            title=f'{player_name} - Bowling Performance Analysis',
            height=600,
            showlegend=False
        )
        
        return fig
    
    def create_radar_chart(self, stats: Dict, player_type: str) -> go.Figure:
        """Create radar chart for player performance metrics"""
        if player_type == 'bat':
            categories = ['Average', 'Strike Rate', 'Boundary %', 'Consistency']
            values = [
                min(stats.get('average', 0) / 50, 1),  # Normalize to 0-1
                min(stats.get('strike_rate', 0) / 150, 1),
                min(stats.get('boundary_percentage', 0) / 20, 1),
                min(stats.get('average', 0) / 40, 1)
            ]
        else:
            categories = ['Economy', 'Bowling Avg', 'Dot Ball %', 'Wicket Taking']
            values = [
                max(0, 1 - stats.get('economy', 0) / 8),  # Lower economy is better
                max(0, 1 - stats.get('bowling_average', 0) / 50),  # Lower average is better
                min(stats.get('dot_ball_percentage', 0) / 60, 1),
                min(stats.get('wickets', 0) / 20, 1)
            ]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=player_type.title(),
            line_color=self.colors['primary']
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )),
            showlegend=True,
            title=f"{player_type.title()} Performance Radar"
        )
        
        return fig
    
    def create_venue_analysis_chart(self, venue_data: Dict, player_type: str) -> go.Figure:
        """Create venue-wise performance analysis"""
        venues = list(venue_data.keys())
        
        if player_type == 'bat':
            metrics = ['average', 'strike_rate']
            metric_names = ['Average', 'Strike Rate']
        else:
            metrics = ['economy', 'bowling_average']
            metric_names = ['Economy', 'Bowling Average']
        
        fig = make_subplots(
            rows=1, cols=len(metrics),
            subplot_titles=metric_names
        )
        
        for i, (metric, name) in enumerate(zip(metrics, metric_names)):
            values = [venue_data[venue][metric] for venue in venues]
            
            fig.add_trace(
                go.Bar(
                    x=venues,
                    y=values,
                    name=name,
                    marker_color=self.colors['primary'] if i == 0 else self.colors['secondary'],
                    text=values,
                    textposition='auto'
                ),
                row=1, col=i+1
        )
        
        fig.update_layout(
            title=f'Performance by Venue - {player_type.title()}',
            height=400,
            showlegend=False
        )
        
        return fig
    
    def create_competition_analysis_chart(self, competition_data: Dict, player_type: str) -> go.Figure:
        """Create competition-wise performance analysis"""
        competitions = list(competition_data.keys())
        
        if player_type == 'bat':
            averages = [data['average'] for data in competition_data.values()]
            strike_rates = [data['strike_rate'] for data in competition_data.values()]
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=averages,
                y=strike_rates,
                mode='markers+text',
                text=competitions,
                textposition='top center',
                marker=dict(
                    size=15,
                    color=self.colors['primary']
                ),
                name='Competitions'
            ))
            
            fig.update_layout(
                title=f'{player_type.title()} Performance by Competition',
                xaxis_title='Average',
                yaxis_title='Strike Rate',
                height=500
            )
        else:
            economies = [data['economy'] for data in competition_data.values()]
            bowling_averages = [data['bowling_average'] for data in competition_data.values()]
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=economies,
                y=bowling_averages,
                mode='markers+text',
                text=competitions,
                textposition='top center',
                marker=dict(
                    size=15,
                    color=self.colors['warning']
                ),
                name='Competitions'
            ))
            
            fig.update_layout(
                title=f'{player_type.title()} Performance by Competition',
                xaxis_title='Economy',
                yaxis_title='Bowling Average',
                height=500
            )
        
        return fig
    
    def create_timeline_chart(self, data: pd.DataFrame, player_type: str) -> go.Figure:
        """Create performance timeline chart"""
        if data.empty:
            return go.Figure()
        
        # Group by year and calculate performance metrics
        yearly_stats = data.groupby('year').agg({
            'score': 'sum',
            'out': 'sum',
            'ball': 'count'
        }).reset_index()
        
        if player_type == 'bat':
            yearly_stats['average'] = yearly_stats['score'] / yearly_stats['out'].replace(0, np.nan)
            yearly_stats['strike_rate'] = (yearly_stats['score'] / yearly_stats['ball'] * 100).fillna(0)
            
            fig = make_subplots(
                rows=2, cols=1,
                subplot_titles=('Average Over Time', 'Strike Rate Over Time'),
                vertical_spacing=0.1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=yearly_stats['year'],
                    y=yearly_stats['average'],
                    mode='lines+markers',
                    name='Average',
                    line=dict(color=self.colors['primary'], width=3)
                ),
                row=1, col=1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=yearly_stats['year'],
                    y=yearly_stats['strike_rate'],
                    mode='lines+markers',
                    name='Strike Rate',
                    line=dict(color=self.colors['secondary'], width=3)
                ),
                row=2, col=1
            )
        else:
            yearly_stats['economy'] = (yearly_stats['score'] / (yearly_stats['ball'] / 6)).fillna(0)
            yearly_stats['bowling_average'] = (yearly_stats['score'] / yearly_stats['out']).replace(np.inf, np.nan)
            
            fig = make_subplots(
                rows=2, cols=1,
                subplot_titles=('Economy Over Time', 'Bowling Average Over Time'),
                vertical_spacing=0.1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=yearly_stats['year'],
                    y=yearly_stats['economy'],
                    mode='lines+markers',
                    name='Economy',
                    line=dict(color=self.colors['warning'], width=3)
                ),
                row=1, col=1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=yearly_stats['year'],
                    y=yearly_stats['bowling_average'],
                    mode='lines+markers',
                    name='Bowling Average',
                    line=dict(color=self.colors['info'], width=3)
                ),
                row=2, col=1
            )
        
        fig.update_layout(
            title=f'{player_type.title()} Performance Timeline',
            height=600,
            showlegend=False
        )
        
        return fig
    
    def create_strengths_weaknesses_chart(self, strengths: List[str], weaknesses: List[str]) -> go.Figure:
        """Create strengths and weaknesses visualization"""
        categories = ['Strengths', 'Weaknesses']
        values = [len(strengths), len(weaknesses)]
        colors = [self.colors['success'], self.colors['warning']]
        
        fig = go.Figure(data=[
            go.Bar(
                x=categories,
                y=values,
                marker_color=colors,
                text=values,
                textposition='auto'
            )
        ])
        
        fig.update_layout(
            title='Strengths vs Weaknesses Summary',
            yaxis_title='Count',
            height=400
        )
        
        return fig
