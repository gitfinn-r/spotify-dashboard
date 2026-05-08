# 🎵 Spotify Listening Dashboard

A Streamlit web app that visualizes your Spotify listening habits using the Spotify API.

## Features

- **Overview Dashboard**: Recently played tracks and quick stats
- **Top Tracks**: Your most listened to songs across different time periods
- **Top Artists**: Favorite artists and genre distribution
- **Audio Analysis**: Musical characteristics (danceability, energy, valence, etc.)

## Setup Instructions

### 1. Create a Spotify Developer App

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Log in with your Spotify account
3. Click **"Create App"**
4. Fill in the details:
   - **App Name**: "My Spotify Dashboard" (or whatever you want)
   - **App Description**: "Personal listening analytics"
   - **Redirect URI**: `http://127.0.0.1:8501/`
   - Check the terms and conditions box
5. Click **"Save"**
6. Click **"Settings"** on your new app
7. Copy your **Client ID** and **Client Secret** (you'll need these!)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install streamlit spotipy pandas plotly
```

### 3. Run the App

```bash
streamlit run spotify_dashboard.py
```

The app will open in your browser at `http://localhost:8501`

### 4. Authenticate

1. Enter your **Client ID** and **Client Secret** in the sidebar
2. You'll be redirected to Spotify to authorize the app
3. After authorizing, you'll be redirected back to your dashboard
4. Enjoy exploring your music data!

## What You'll Learn

- **Streamlit**: Building interactive web apps with Python
- **API Integration**: Working with Spotify's REST API
- **Data Visualization**: Creating charts with Plotly
- **OAuth 2.0**: User authentication flow
- **Data Analysis**: Processing and analyzing music data with pandas

## Next Steps to Customize

1. **Add more visualizations**: 
   - Listening time by day of week
   - Track popularity over time
   - Mood analysis over different time periods

2. **Export functionality**:
   - Download data as CSV
   - Generate shareable reports

3. **Advanced features**:
   - Playlist recommendations based on your taste
   - Compare your taste with friends
   - Track discovery rate (new vs familiar artists)

4. **Styling**:
   - Custom themes and colors
   - Add album artwork
   - Better layout and responsiveness

## Troubleshooting

**"Invalid redirect URI"**: Make sure you added `http://127.0.0.1:8501/` exactly (with the trailing slash) in your Spotify app settings.

**"No credentials provided"**: Enter your Client ID and Secret in the sidebar.

**Connection errors**: Check your internet connection and that your Spotify app is active.

## Resources

- [Spotify Web API Documentation](https://developer.spotify.com/documentation/web-api)
- [Spotipy Documentation](https://spotipy.readthedocs.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
