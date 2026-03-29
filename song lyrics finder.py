import streamlit as st

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://static.vecteezy.com/system/resources/previews/021/990/502/large_2x/colorful-music-notes-background-with-sheet-music-disc-and-treble-clef-illustration-ai-generative-free-photo.jpg");
        background-size: cover;
        background-position: center;
        background-color: lavender;
        color: white;
        font-family: 'Music', sans-serif;
        text-align: center;
    }
    """,
    unsafe_allow_html=True,
)

st.title("🎵 Song Lyrics Finder")
st.write("Enter the name of a song and the movie to find the lyrics.")

song_name = st.text_input("Song Name")
movie_name = st.text_input("Movie Name")

if st.button("Find Lyrics"):
    if song_name and movie_name:
        st.write(f"Searching for lyrics of '{song_name}' from {movie_name}...")
        display_lyrics(song_name, movie_name)
    else:
        st.error("Please enter both song name and movie name.")


def display_lyrics(song_name, movie_name):
    st.write("Lyrics, unfortunately, are not available at the moment. Please try again later.")
