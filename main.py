import streamlit as st
from google import genai

st.set_page_config(page_title="ORIGAMI Demo", page_icon="📄", layout="centered")
st.title("ORIGAMI — Fold the Noise Into Meaning")
st.caption("Lightweight Demo Prototype (Text working; PDF & YouTube stubbed)")


# --- 1. Basic Chunker (Demo) ---
def chunk_text(text: str, max_chars: int = 1500) -> list[str]:
    """Splits long text into fixed-size chunks for demo purposes."""
    return [text[i : i + max_chars] for i in range(0, len(text), max_chars)]


# --- 2. Summarizer (Live API or Mock Mode) ---
def summarize_demo(chunks: list[str], api_key: str) -> str:
    # Demo fallback when no API key is entered
    if not api_key:
        preview = chunks[0][:180].replace("\n", " ")
        return (
            "**[Demo Mock Summary — add a Gemini API key in the sidebar for live output]**\n\n"
            f"- **Chunks processed:** {len(chunks)}\n"
            f"- **Core gist:** {preview}...\n"
            "- **Key point:** Pipeline verified (Ingest → Split → Summarize)."
        )

    client = genai.Client(api_key=api_key)
    # Demo only: summarizes the first chunk to keep latency & token usage low
    prompt = (
        "Provide a 2-sentence summary followed by 3 concise bullet points "
        f"for the following text:\n\n{chunks[0]}"
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
    )
    return response.text


# --- Sidebar Config ---
with st.sidebar:
    st.header("Demo Settings")
    api_key = st.text_input("Gemini API Key (optional)", type="password")
    chunk_size = st.number_input("Chunk size (chars)", min_value=500, max_value=5000, value=1500)

# --- 3. Input Tabs (Matches Core Protocol) ---
tab_text, tab_pdf, tab_yt = st.tabs(["Article / Text", "PDF (Stub)", "YouTube (Stub)"])

with tab_text:
    user_text = st.text_area("Paste a long article or passage:", height=200)
    if st.button("Fold & Summarize", type="primary"):
        if not user_text.strip():
            st.warning("Please paste some text first.")
        else:
            chunks = chunk_text(user_text, max_chars=int(chunk_size))
            st.info(f"Split input into **{len(chunks)} chunk(s)**.")
            with st.spinner("Folding noise into meaning..."):
                result = summarize_demo(chunks, api_key)
            st.subheader("Summary")
            st.markdown(result)

with tab_pdf:
    st.file_uploader("Upload a PDF", type=["pdf"], disabled=True)
    st.info("Demo placeholder: To be connect `pypdf` here in the full version.")

with tab_yt:
    st.text_input("Paste YouTube URL", disabled=True)
    st.info("Demo placeholder: To be connected with `youtube-transcript-api` here in the full version.")