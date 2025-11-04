# 🏛️ Art Explorer – Open API Demo (Met Museum)
# Data source: The Metropolitan Museum of Art Collection API
# Author: Your Name

import streamlit as st
import requests
from io import BytesIO
from PIL import Image

st.set_page_config(page_title="Art Explorer", layout="wide")

st.title("🏛️ Art Explorer (Open API)")
st.write("Explore artworks from The Metropolitan Museum of Art using its Open Access API.")
st.caption("Example: search 'flower', 'Van Gogh', or 'Egypt'.")

query = st.text_input("🔍 Search for artworks", "flower")
count = st.slider("Number of results", 3, 10, 5)

SEARCH_URL = "https://collectionapi.metmuseum.org/public/collection/v1/search"
OBJECT_URL = "https://collectionapi.metmuseum.org/public/collection/v1/objects/{}"

def search_objects(q, n=5):
    r = requests.get(SEARCH_URL, params={"q": q})
    ids = r.json().get("objectIDs", [])
    return ids[:n] if ids else []

def fetch_object(object_id):
    r = requests.get(OBJECT_URL.format(object_id))
    return r.json() if r.status_code == 200 else None

if st.button("Search Artworks"):
    with st.spinner("Loading..."):
        ids = search_objects(query, count)
        if not ids:
            st.warning("No artworks found.")
        for object_id in ids:
            data = fetch_object(object_id)
            if not data:
                continue
            title = data.get("title", "Untitled")
            artist = data.get("artistDisplayName", "Unknown Artist")
            date = data.get("objectDate", "")
            img = data.get("primaryImageSmall", "")
            st.subheader(title)
            st.write(f"**Artist:** {artist}  \n**Date:** {date}")
            if img:
                try:
                    st.image(Image.open(BytesIO(requests.get(img).content)), use_container_width=True)
                except:
                    st.text("(Image unavailable)")
            st.write("---")

st.caption("Made with ❤️ using Streamlit • Data source: The MET Open API")
