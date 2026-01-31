import webbrowser
from statistics import mode
import emotions  # This starts the webcam
from user_preferences import get_user_preferences

def play_music(emotion, prefs):
    # Base mood queries
    mood_queries = {
        "happy": "upbeat happy songs",
        "sad": "lofi sad songs",
        "angry": "energetic rock songs",
        "surprise": "dance party hits",
        "neutral": "chill ambient music",
        "fear": "calming nature music",
        "disgust": "popular top hits"
    }

    query_mood = mood_queries.get(emotion, "popular music")
    language = prefs.get('language', 'English')
    artist = prefs.get('artist', '')

    # Construct the final YouTube Search Query
    # Example: "Arijit Singh Hindi sad lofi songs"
    search_terms = f"{artist} {language} {query_mood}".strip().replace(" ", "+")
    url = f"https://www.youtube.com/results?search_query={search_terms}"
    
    print(f"\n>>> Results for: {language} | {artist if artist else 'Any Artist'} | {emotion.upper()}")
    webbrowser.open(url)

if __name__ == "__main__":
    # Step 1: Get Preferences first
    user_prefs = get_user_preferences()

    # Step 2: Start Emotion Detection (Webcam opens)
    print("Capturing emotion... Press 'q' to get recommendation.")
    
    try:
        # Wait for the user to press 'q' in the emotions window
        final_mood = mode(emotions.emotion_window)
        
        # Step 3: Play music based on both mood and preferences
        play_music(final_mood, user_prefs)
    except Exception as e:
        print(f"Error: {e}")
        play_music("neutral", user_prefs)