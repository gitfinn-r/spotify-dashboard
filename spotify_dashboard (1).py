import streamlit as st
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page config
st.set_page_config(page_title="My Spotify Dashboard", page_icon="🎵", layout="wide")

# Title
st.title("🎵 My Spotify Listening Dashboard")

# Sidebar for setup instructions
with st.sidebar:
    st.header("Setup Instructions")
    st.markdown("""
    **1. Create a Spotify App:**
    - Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
    - Click "Create App"
    - Click "Settings"
    - Add Redirect URI: `https://spotify-dashboard-zgathiyn6x6393nvet27rz.streamlit.app/`
    
    **2. Get your credentials:**
    - Copy Client ID and Client Secret
    - Paste them below
    """)
    
    client_id = st.text_input("Client ID", type="password")
    client_secret = st.text_input("Client Secret", type="password")
    
    if client_id and client_secret:
        st.success("✅ Credentials set!")
    else:
        st.warning("⚠️ Enter credentials to continue")

# Only proceed if credentials are provided
if client_id and client_secret:
    
    # Set up Spotify authentication
    try:
        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri="https://spotify-dashboard-zgathiyn6x6393nvet27rz.streamlit.app/",
            scope="user-top-read user-read-recently-played user-library-read"
        ))
        
        # Test connection
        user = sp.current_user()
        st.sidebar.success(f"🎧 Connected as: **{user['display_name']}**")
        
        # Main dashboard
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🎵 Top Tracks", "🎤 Top Artists", "🎼 Audio Analysis"])
        
        with tab1:
            st.header("Your Listening Overview")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Recently Played")
                recent = sp.current_user_recently_played(limit=10)
                
                recent_data = []
                for item in recent['items']:
                    track = item['track']
                    played_at = datetime.fromisoformat(item['played_at'].replace('Z', '+00:00'))
                    recent_data.append({
                        'Track': track['name'],
                        'Artist': track['artists'][0]['name'],
                        'Played At': played_at.strftime('%Y-%m-%d %H:%M')
                    })
                
                df_recent = pd.DataFrame(recent_data)
                st.dataframe(df_recent, use_container_width=True, hide_index=True)
            
            with col2:
                st.subheader("Quick Stats")
                
                # Get top tracks for stats
                top_tracks_short = sp.current_user_top_tracks(time_range='short_term', limit=50)
                top_artists_short = sp.current_user_top_artists(time_range='short_term', limit=50)
                
                st.metric("Top Tracks (4 weeks)", len(top_tracks_short['items']))
                st.metric("Top Artists (4 weeks)", len(top_artists_short['items']))
                
                # Most played artist recently
                if top_artists_short['items']:
                    top_artist = top_artists_short['items'][0]
                    st.metric("Current Favorite Artist", top_artist['name'])
        
        with tab2:
            st.header("🎵 Your Top Tracks")
            
            time_range = st.selectbox(
                "Time Period",
                ["Last 4 Weeks", "Last 6 Months", "All Time"],
                key="tracks_time"
            )
            
            time_range_map = {
                "Last 4 Weeks": "short_term",
                "Last 6 Months": "medium_term",
                "All Time": "long_term"
            }
            
            top_tracks = sp.current_user_top_tracks(
                time_range=time_range_map[time_range], 
                limit=20
            )
            
            tracks_data = []
            for idx, track in enumerate(top_tracks['items'], 1):
                tracks_data.append({
                    'Rank': idx,
                    'Track': track['name'],
                    'Artist': ', '.join([artist['name'] for artist in track['artists']]),
                    'Album': track['album']['name'],
                    'Popularity': track['popularity']
                })
            
            df_tracks = pd.DataFrame(tracks_data)
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.dataframe(df_tracks, use_container_width=True, hide_index=True)
            
            with col2:
                fig = px.bar(
                    df_tracks.head(10), 
                    x='Popularity', 
                    y='Track',
                    orientation='h',
                    title='Top 10 Track Popularity'
                )
                fig.update_layout(yaxis={'categoryorder': 'total ascending'})
                st.plotly_chart(fig, use_container_width=True)
        
        with tab3:
            st.header("🎤 Your Top Artists")
            
            time_range = st.selectbox(
                "Time Period",
                ["Last 4 Weeks", "Last 6 Months", "All Time"],
                key="artists_time"
            )
            
            time_range_map = {
                "Last 4 Weeks": "short_term",
                "Last 6 Months": "medium_term",
                "All Time": "long_term"
            }
            
            top_artists = sp.current_user_top_artists(
                time_range=time_range_map[time_range], 
                limit=20
            )
            
            artists_data = []
            for idx, artist in enumerate(top_artists['items'], 1):
                artists_data.append({
                    'Rank': idx,
                    'Artist': artist['name'],
                    'Genres': ', '.join(artist['genres'][:3]) if artist['genres'] else 'N/A',
                    'Popularity': artist['popularity'],
                    'Followers': f"{artist['followers']['total']:,}"
                })
            
            df_artists = pd.DataFrame(artists_data)
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.dataframe(df_artists, use_container_width=True, hide_index=True)
            
            with col2:
                # Genre distribution
                all_genres = []
                for artist in top_artists['items']:
                    all_genres.extend(artist['genres'])
                
                if all_genres:
                    genre_counts = pd.Series(all_genres).value_counts().head(10)
                    fig = px.pie(
                        values=genre_counts.values,
                        names=genre_counts.index,
                        title='Your Top Genres'
                    )
                    st.plotly_chart(fig, use_container_width=True)
        
        with tab4:
            st.header("🎼 Audio Features Analysis")
            st.markdown("Analyzing the musical characteristics of your top tracks...")
            
            # Get audio features for top tracks
            top_tracks = sp.current_user_top_tracks(time_range='medium_term', limit=50)
            track_ids = [track['id'] for track in top_tracks['items']]
            
            audio_features = sp.audio_features(track_ids)
            
            # Create DataFrame
            features_data = []
            for track, features in zip(top_tracks['items'], audio_features):
                if features:  # Sometimes features can be None
                    features_data.append({
                        'Track': track['name'],
                        'Artist': track['artists'][0]['name'],
                        'Danceability': features['danceability'],
                        'Energy': features['energy'],
                        'Valence': features['valence'],  # Musical positivity
                        'Acousticness': features['acousticness'],
                        'Instrumentalness': features['instrumentalness'],
                        'Speechiness': features['speechiness'],
                        'Tempo': features['tempo']
                    })
            
            df_features = pd.DataFrame(features_data)
            
            # Average features
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Avg Danceability", f"{df_features['Danceability'].mean():.2f}")
            with col2:
                st.metric("Avg Energy", f"{df_features['Energy'].mean():.2f}")
            with col3:
                st.metric("Avg Valence", f"{df_features['Valence'].mean():.2f}")
            with col4:
                st.metric("Avg Tempo", f"{df_features['Tempo'].mean():.0f} BPM")
            
            # Radar chart of average features
            avg_features = df_features[['Danceability', 'Energy', 'Valence', 'Acousticness', 'Speechiness']].mean()
            
            fig = go.Figure(data=go.Scatterpolar(
                r=avg_features.values,
                theta=avg_features.index,
                fill='toself',
                name='Your Music Profile'
            ))
            
            fig.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
                title="Your Music Characteristics Profile"
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Scatter plot: Energy vs Danceability
            st.subheader("Energy vs Danceability")
            fig = px.scatter(
                df_features, 
                x='Energy', 
                y='Danceability',
                hover_data=['Track', 'Artist'],
                title='How energetic and danceable are your favorite tracks?',
                color='Valence',
                color_continuous_scale='RdYlGn'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Show full data
            with st.expander("View Full Audio Features Data"):
                st.dataframe(df_features, use_container_width=True)
    
    except Exception as e:
        st.error(f"Error connecting to Spotify: {str(e)}")
        st.info("Make sure you've set your redirect URI correctly and authorized the app.")

else:
    st.info("👈 Enter your Spotify API credentials in the sidebar to get started!")
    
    st.markdown("""
    ### What you'll see:
    - 📊 **Overview**: Recently played tracks and quick stats
    - 🎵 **Top Tracks**: Your most listened to songs
    - 🎤 **Top Artists**: Your favorite artists and genres
    - 🎼 **Audio Analysis**: Musical characteristics of your taste (danceability, energy, mood)
    
    ### Features:
    - Different time ranges (last 4 weeks, 6 months, all time)
    - Interactive charts and visualizations
    - Audio features analysis using Spotify's ML data
    - Real-time data from your account
    """)
