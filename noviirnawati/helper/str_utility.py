def extract_playlist_id(url: str) -> str:
    """
    Extract playlist ID from Spotify playlist URL
    
    Args:
        url: Spotify playlist URL
        
    Returns:
        Playlist ID or empty string if invalid
    """
    if not url or not isinstance(url, str):
        return ""
    
    # Check if it's a valid Spotify playlist URL
    if not url.startswith("https://open.spotify.com/playlist/"):
        return ""
    
    # Split URL and get the playlist ID part
    splitted_url = url.split("/")
    if len(splitted_url) < 5:
        return ""
    
    # Get the playlist ID (should be the 5th element, index 4)
    playlist_id = splitted_url[4]
    
    # Remove query parameters if present
    if "?" in playlist_id:
        playlist_id = playlist_id.split("?")[0]
    
    return playlist_id
