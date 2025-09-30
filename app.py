import streamlit as st
import pandas as pd
import numpy as np
from database import CricketDatabase
from batter_analyzer import BatterAnalyzer
from bowler_analyzer import BowlerAnalyzer
from visualizations import CricketVisualizations
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="Cricket Player Analyzer",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .strength-item {
        color: #2ca02c;
        font-weight: bold;
    }
    .weakness-item {
        color: #d62728;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🏏 Cricket Player Analyzer</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Initialize database connection
    try:
        db = CricketDatabase()
        viz = CricketVisualizations()
    except Exception as e:
        st.error(f"Database connection failed: {str(e)}")
        st.info("Please check your database configuration in the .env file")
        return
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Analysis Options")
        
        # Player selection
        try:
            all_players = db.get_all_players()
            selected_player = st.selectbox(
                "Select Player:",
                options=all_players,
                index=0 if all_players else None
            )
        except Exception as e:
            st.error(f"Error loading players: {str(e)}")
            return
        
        # Analysis type
        analysis_type = st.radio(
            "Analysis Type:",
            ["Batter Analysis", "Bowler Analysis"],
            index=0
        )
        
        # Additional filters
        st.subheader("📊 Additional Filters")
        
        # Year range
        year_range = st.slider(
            "Year Range:",
            min_value=2010,
            max_value=2024,
            value=(2015, 2024),
            step=1
        )
        
        # Competition filter
        competitions = st.multiselect(
            "Competitions:",
            options=["All", "IPL", "ODI", "T20I", "Test", "BBL", "PSL"],
            default=["All"]
        )
    
    if not selected_player:
        st.warning("Please select a player to analyze")
        return
    
    # Main content
    st.header(f"📈 Analysis for {selected_player}")
    
    # Load player data
    try:
        if analysis_type == "Batter Analysis":
            player_data = db.get_player_data(selected_player, 'bat')
            if player_data.empty:
                st.warning(f"No batting data found for {selected_player}")
                return
            
            # Initialize analyzer
            analyzer = BatterAnalyzer(player_data)
            
            # Get basic stats
            basic_stats = analyzer.get_basic_stats()
            
            # Display basic statistics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Runs", basic_stats.get('total_runs', 0))
            with col2:
                st.metric("Average", basic_stats.get('average', 0))
            with col3:
                st.metric("Strike Rate", f"{basic_stats.get('strike_rate', 0):.1f}")
            with col4:
                st.metric("Boundary %", f"{basic_stats.get('boundary_percentage', 0):.1f}%")
            
            # Conditions analysis
            st.subheader("🎯 Performance by Conditions")
            conditions_analysis = analyzer.analyze_by_conditions()
            
            # Create tabs for different condition analyses
            tab1, tab2, tab3, tab4 = st.tabs(["🏟️ Venue", "🏏 Bowling Style", "🌅 Day/Night", "🏆 Competition"])
            
            with tab1:
                if conditions_analysis.get('venue'):
                    venue_fig = viz.create_venue_analysis_chart(conditions_analysis['venue'], 'bat')
                    st.plotly_chart(venue_fig, use_container_width=True)
                else:
                    st.info("No venue data available")
            
            with tab2:
                if conditions_analysis.get('bowling_style'):
                    bowling_style_fig = viz.create_batter_performance_chart(conditions_analysis['bowling_style'], selected_player)
                    st.plotly_chart(bowling_style_fig, use_container_width=True)
                else:
                    st.info("No bowling style data available")
            
            with tab3:
                if conditions_analysis.get('day_night'):
                    day_night_fig = viz.create_batter_performance_chart(conditions_analysis['day_night'], selected_player)
                    st.plotly_chart(day_night_fig, use_container_width=True)
                else:
                    st.info("No day/night data available")
            
            with tab4:
                if conditions_analysis.get('competition'):
                    competition_fig = viz.create_competition_analysis_chart(conditions_analysis['competition'], 'bat')
                    st.plotly_chart(competition_fig, use_container_width=True)
                else:
                    st.info("No competition data available")
            
            # Strengths and weaknesses
            st.subheader("💪 Strengths & Weaknesses")
            strengths_weaknesses = analyzer.identify_strengths_weaknesses()
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("✅ Strengths")
                if strengths_weaknesses['strengths']:
                    for strength in strengths_weaknesses['strengths']:
                        st.markdown(f"<div class='strength-item'>• {strength}</div>", unsafe_allow_html=True)
                else:
                    st.info("No significant strengths identified")
            
            with col2:
                st.subheader("⚠️ Areas for Improvement")
                if strengths_weaknesses['weaknesses']:
                    for weakness in strengths_weaknesses['weaknesses']:
                        st.markdown(f"<div class='weakness-item'>• {weakness}</div>", unsafe_allow_html=True)
                else:
                    st.info("No significant weaknesses identified")
            
            # Recommendations
            st.subheader("💡 Recommendations")
            recommendations = analyzer.get_recommendations()
            if recommendations:
                for i, rec in enumerate(recommendations, 1):
                    st.markdown(f"{i}. {rec}")
            else:
                st.info("No specific recommendations available")
            
            # Radar chart
            st.subheader("📊 Performance Radar")
            radar_fig = viz.create_radar_chart(basic_stats, 'bat')
            st.plotly_chart(radar_fig, use_container_width=True)
            
        else:  # Bowler Analysis
            player_data = db.get_player_data(selected_player, 'bowl')
            if player_data.empty:
                st.warning(f"No bowling data found for {selected_player}")
                return
            
            # Initialize analyzer
            analyzer = BowlerAnalyzer(player_data)
            
            # Get basic stats
            basic_stats = analyzer.get_basic_stats()
            
            # Display basic statistics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Wickets", basic_stats.get('wickets', 0))
            with col2:
                st.metric("Economy Rate", basic_stats.get('economy', 0))
            with col3:
                st.metric("Bowling Average", basic_stats.get('bowling_average', 0))
            with col4:
                st.metric("Dot Ball %", f"{basic_stats.get('dot_ball_percentage', 0):.1f}%")
            
            # Conditions analysis
            st.subheader("🎯 Performance by Conditions")
            conditions_analysis = analyzer.analyze_by_conditions()
            
            # Create tabs for different condition analyses
            tab1, tab2, tab3, tab4 = st.tabs(["🏟️ Venue", "👥 Batting Hand", "🌅 Day/Night", "🏆 Competition"])
            
            with tab1:
                if conditions_analysis.get('venue'):
                    venue_fig = viz.create_venue_analysis_chart(conditions_analysis['venue'], 'bowl')
                    st.plotly_chart(venue_fig, use_container_width=True)
                else:
                    st.info("No venue data available")
            
            with tab2:
                if conditions_analysis.get('batting_hand'):
                    batting_hand_fig = viz.create_bowler_performance_chart(conditions_analysis['batting_hand'], selected_player)
                    st.plotly_chart(batting_hand_fig, use_container_width=True)
                else:
                    st.info("No batting hand data available")
            
            with tab3:
                if conditions_analysis.get('day_night'):
                    day_night_fig = viz.create_bowler_performance_chart(conditions_analysis['day_night'], selected_player)
                    st.plotly_chart(day_night_fig, use_container_width=True)
                else:
                    st.info("No day/night data available")
            
            with tab4:
                if conditions_analysis.get('competition'):
                    competition_fig = viz.create_competition_analysis_chart(conditions_analysis['competition'], 'bowl')
                    st.plotly_chart(competition_fig, use_container_width=True)
                else:
                    st.info("No competition data available")
            
            # Strengths and weaknesses
            st.subheader("💪 Strengths & Weaknesses")
            strengths_weaknesses = analyzer.identify_strengths_weaknesses()
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("✅ Strengths")
                if strengths_weaknesses['strengths']:
                    for strength in strengths_weaknesses['strengths']:
                        st.markdown(f"<div class='strength-item'>• {strength}</div>", unsafe_allow_html=True)
                else:
                    st.info("No significant strengths identified")
            
            with col2:
                st.subheader("⚠️ Areas for Improvement")
                if strengths_weaknesses['weaknesses']:
                    for weakness in strengths_weaknesses['weaknesses']:
                        st.markdown(f"<div class='weakness-item'>• {weakness}</div>", unsafe_allow_html=True)
                else:
                    st.info("No significant weaknesses identified")
            
            # Recommendations
            st.subheader("💡 Recommendations")
            recommendations = analyzer.get_recommendations()
            if recommendations:
                for i, rec in enumerate(recommendations, 1):
                    st.markdown(f"{i}. {rec}")
            else:
                st.info("No specific recommendations available")
            
            # Radar chart
            st.subheader("📊 Performance Radar")
            radar_fig = viz.create_radar_chart(basic_stats, 'bowl')
            st.plotly_chart(radar_fig, use_container_width=True)
        
        # Timeline analysis
        st.subheader("📈 Performance Timeline")
        timeline_fig = viz.create_timeline_chart(player_data, analysis_type.split()[0].lower())
        st.plotly_chart(timeline_fig, use_container_width=True)
        
        # Summary
        st.subheader("📋 Analysis Summary")
        strengths_weaknesses = analyzer.identify_strengths_weaknesses()
        summary_fig = viz.create_strengths_weaknesses_chart(
            strengths_weaknesses['strengths'],
            strengths_weaknesses['weaknesses']
        )
        st.plotly_chart(summary_fig, use_container_width=True)
        
    except Exception as e:
        st.error(f"Error analyzing player: {str(e)}")
        st.info("Please check if the player exists in the database and has sufficient data")
    
    finally:
        # Close database connection
        db.close()

if __name__ == "__main__":
    main()
