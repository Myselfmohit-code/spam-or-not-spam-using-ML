import streamlit as st
import pickle

# Set page config for a premium feel
st.set_page_config(
    page_title="Spam Detector AI",
    page_icon="🛡️",
    layout="centered"
)

# Custom CSS for a vibrant and dynamic design
st.markdown("""
<style>
    /* Main Background & Typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Vibrant Gradient Title */
    h1 {
        background: linear-gradient(90deg, #ec4899, #8b5cf6, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    
    /* Subtle subtitle */
    .subtitle-text {
        text-align: center;
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }

    /* Glow effect on Text Area Focus */
    .stTextArea textarea:focus {
        border: 1px solid #8b5cf6 !important;
        box-shadow: 0 0 10px rgba(139, 92, 246, 0.5) !important;
    }

    /* Premium Button */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #ec4899, #8b5cf6);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(139, 92, 246, 0.4);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# UI Elements
st.title("Spam Detector AI")
st.markdown('<p class="subtitle-text">Instantly classify emails and text messages with state-of-the-art AI</p>', unsafe_allow_html=True)

# Load the Model
@st.cache_resource
def load_model():
    with open('spam_model.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
except Exception as e:
    st.error(f"Failed to load model: {e}")
    st.stop()

# Input area
user_input = st.text_area("Message Content", height=200, placeholder="Paste the message or email here...")

# Analyze Button
if st.button("✨ Analyze Message"):
    if user_input.strip():
        with st.spinner("Analyzing semantics..."):
            # Inference
            prediction = model.predict([user_input])[0]
            
            st.markdown("### Analysis Result")
            if prediction == 1:
                st.error("🚨 **ALERT:** This message is classified as **SPAM**.")
                st.markdown("This looks like unsolicited material.")
            else:
                st.success("✅ **SAFE:** This message is classified as **NOT SPAM** (Ham).")
                st.markdown("This looks like a legitimate message.")
    else:
        st.warning("Please enter some text to analyze.")
