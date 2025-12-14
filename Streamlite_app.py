import streamlit as st
import requests
from PIL import Image
import io
import time

# Page configuration
st.set_page_config(
    page_title="COVID-19 X-Ray Detection",
    page_icon="🫁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Enhanced Design
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Global Styles */
    .main {
        padding: 1.5rem;
        max-width: 1400px;
        margin: 0 auto;
    }
    
    /* Typography */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Header Styling */
    h1 {
        color: #1e3a8a;
        font-size: clamp(1.8rem, 4vw, 2.5rem) !important;
        text-align: center;
        margin-bottom: 0.5rem !important;
        font-weight: 700 !important;
    }
    
    h2 {
        font-size: clamp(1.3rem, 3vw, 1.8rem) !important;
    }
    
    h3 {
        font-size: clamp(1.1rem, 2.5vw, 1.4rem) !important;
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #64748b;
        font-size: clamp(0.9rem, 2vw, 1.1rem);
        margin-bottom: 2rem;
    }
    
    /* Button Styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #3b82f6 0%, #1e40af 100%);
        color: white;
        padding: clamp(0.6rem, 2vw, 0.9rem);
        font-size: clamp(0.95rem, 2vw, 1.15rem);
        font-weight: 600;
        border-radius: 12px;
        border: none;
        margin-top: 1rem;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1e3a8a 100%);
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
        transform: translateY(-2px);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f8fafc 0%, #e2e8f0 100%);
        padding: 1rem;
    }
    
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #1e3a8a;
        font-size: clamp(1rem, 2.5vw, 1.3rem) !important;
        margin-bottom: 1rem !important;
    }
    
    /* Result Box Styling */
    .result-box {
        padding: clamp(1rem, 3vw, 2rem);
        border-radius: 16px;
        margin: 1.5rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
        text-align: center;
    }
    
    .result-box:hover {
        transform: scale(1.02);
    }
    
    .result-box h2 {
        margin: 0 0 0.5rem 0 !important;
        font-size: clamp(1.5rem, 4vw, 2.2rem) !important;
    }
    
    .result-box h3 {
        margin: 0 !important;
        font-size: clamp(1.2rem, 3vw, 1.6rem) !important;
        font-weight: 500 !important;
    }
    
    .covid {
        background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
        border: 3px solid #ef4444;
    }
    
    .normal {
        background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
        border: 3px solid #10b981;
    }
    
    .pneumonia {
        background: linear-gradient(135deg, #fed7aa 0%, #fdba74 100%);
        border: 3px solid #f59e0b;
    }
    
    /* Upload Box Styling */
    [data-testid="stFileUploader"] {
        background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
        border-radius: 16px;
        padding: clamp(1rem, 3vw, 2rem);
        border: 2px dashed #94a3b8;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #3b82f6;
        background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
    }
    
    /* Image Container */
    [data-testid="stImage"] {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
    }
    
    /* Info/Warning/Success Boxes */
    .stAlert {
        border-radius: 12px;
        padding: clamp(0.8rem, 2vw, 1.2rem);
        font-size: clamp(0.85rem, 2vw, 1rem);
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%);
        border-radius: 10px;
    }
    
    /* Card-like Sections */
    [data-testid="column"] {
        background: white;
        padding: clamp(1rem, 3vw, 1.5rem);
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        margin: 0.5rem;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #3b82f6 !important;
    }
    
    /* Caption Text */
    .stCaption {
        font-size: clamp(0.75rem, 1.8vw, 0.9rem);
        color: #64748b;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        font-size: clamp(0.8rem, 1.8vw, 0.95rem);
        padding: clamp(1rem, 3vw, 2rem);
        margin-top: 3rem;
        border-top: 2px solid #e2e8f0;
    }
    
    /* Responsive Typography */
    p {
        font-size: clamp(0.9rem, 2vw, 1.05rem);
        line-height: 1.6;
    }
    
    /* Mobile Optimization */
    @media (max-width: 768px) {
        .main {
            padding: 1rem;
        }
        
        [data-testid="column"] {
            margin: 0.25rem;
            padding: 0.8rem;
        }
        
        .result-box {
            padding: 1rem;
        }
        
        [data-testid="stSidebar"] {
            font-size: 0.9rem;
        }
    }
    
    /* Icon Styling */
    .icon {
        font-size: clamp(1.5rem, 4vw, 2.5rem);
        margin-right: 0.5rem;
        vertical-align: middle;
    }
    
    /* Hover Effects */
    .hover-card {
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .hover-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0,0,0,0.15);
    }
    </style>
    """, unsafe_allow_html=True)

# Main Title
st.markdown("""
    <div style='text-align: center; margin-bottom: 2rem;'>
        <h1>🫁 COVID-19 X-Ray Detection System</h1>
        <p class='subtitle'>📤 Upload a chest X-ray image to detect COVID-19, Viral Pneumonia, or Normal condition</p>
    </div>
    """, unsafe_allow_html=True)

# Sidebar Configuration
st.sidebar.markdown("### ⚙️ API Configuration")
api_url = st.sidebar.text_input(
    "🔗 API URL (from Colab ngrok)",
    placeholder="https://xxxx-xx-xxx-xxx-xx.ngrok-free.app",
    help="Paste the ngrok URL from your Colab notebook"
)

# Clean the URL
if api_url:
    api_url = api_url.strip().strip('"').strip("'").rstrip('/')

# Test Connection Button
if st.sidebar.button("🔌 Test Connection"):
    if api_url:
        with st.sidebar:
            with st.spinner("⏳ Testing connection..."):
                try:
                    st.info(f"🔍 Testing: {api_url}")
                    response = requests.get(
                        f"{api_url}/health", 
                        timeout=10,
                        headers={"Accept": "application/json"}
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.success("✅ Connected successfully!")
                        st.json(data)
                    else:
                        st.error(f"❌ Connection failed (Status: {response.status_code})")
                        st.error(f"Response: {response.text}")
                        
                except requests.exceptions.SSLError:
                    st.error("❌ SSL Error: Try using the URL without 'https://' or check if ngrok is running")
                except requests.exceptions.ConnectionError:
                    st.error("❌ Connection Error: Cannot reach the server")
                    st.markdown("""
                    **🔧 Troubleshooting:**
                    - Make sure Colab notebook is running
                    - Check if the URL is correct
                    - Verify ngrok tunnel is active
                    - Try refreshing the ngrok URL
                    """)
                except requests.exceptions.Timeout:
                    st.error("❌ Timeout: Server took too long to respond")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    else:
        st.sidebar.warning("⚠️ Please enter API URL")

st.sidebar.markdown("---")
st.sidebar.markdown("### 📋 Instructions")
st.sidebar.markdown("""
1. 🚀 Run the Colab notebook
2. ⏳ Wait for "COPY THIS URL TO STREAMLIT" message
3. 📋 Copy the ngrok URL (starts with https://)
4. 📝 Paste it in the API URL field above
5. 🔌 Click 'Test Connection'
6. 📤 Upload an X-ray image
7. 🔬 Click 'Analyze X-Ray'
""")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🔍 Common Issues")
st.sidebar.markdown("""
**502 Bad Gateway:**
- Colab kernel might be restarting
- Wait 30 seconds and try again

**Connection Error:**
- Check if Colab notebook is still running
- Regenerate ngrok URL if needed

**Timeout:**
- Increase timeout in code
- Check your internet connection
""")

# Main Content Area - Two Columns
col1, col2 = st.columns([1, 1])

# Left Column - Upload Section
with col1:
    st.markdown("### 📤 Upload X-Ray Image")
    uploaded_file = st.file_uploader(
        "Choose a chest X-ray image",
        type=["jpg", "jpeg", "png"],
        help="Upload a clear chest X-ray image"
    )
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded X-Ray", use_container_width=True)
        
        # Display file information
        st.caption(f"📄 File: {uploaded_file.name} ({uploaded_file.size} bytes)")

# Right Column - Results Section
with col2:
    st.markdown("### 🔍 Analysis Results")
    
    if uploaded_file and api_url:
        if st.button("🔬 Analyze X-Ray"):
            with st.spinner("⏳ Analyzing image... This may take 10-30 seconds..."):
                try:
                    # Prepare the file for upload
                    img_bytes = io.BytesIO()
                    image.save(img_bytes, format=image.format or 'PNG')
                    img_bytes.seek(0)
                    
                    # Send POST request to API
                    files = {"file": (uploaded_file.name, img_bytes, uploaded_file.type)}
                    
                    response = requests.post(
                        f"{api_url}/predict",
                        files=files,
                        timeout=60,  # 60 seconds timeout
                        headers={"Accept": "application/json"}
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        if result.get("success"):
                            predicted_class = result["class"]
                            confidence = result["confidence"]
                            
                            # Determine styling based on prediction
                            box_class = "normal"
                            emoji = "✅"
                            if predicted_class == "COVID-19":
                                box_class = "covid"
                                emoji = "🦠"
                            elif predicted_class == "Viral Pneumonia":
                                box_class = "pneumonia"
                                emoji = "⚠️"
                            
                            # Display main result
                            st.markdown(f"""
                                <div class="result-box {box_class}">
                                    <h2>{emoji} {predicted_class}</h2>
                                    <h3>Confidence: {confidence}%</h3>
                                </div>
                                """, unsafe_allow_html=True)
                            
                            # Show detailed predictions
                            if "all_predictions" in result:
                                st.markdown("### 📊 Detailed Predictions")
                                for class_name, prob in result["all_predictions"].items():
                                    st.progress(prob / 100, text=f"{class_name}: {prob}%")
                            
                            # Medical Recommendations
                            st.markdown("---")
                            st.markdown("### 💡 Recommendations")
                            if predicted_class == "COVID-19":
                                st.warning("""
                                - 👨‍⚕️ Consult a healthcare professional immediately
                                - 🏠 Follow isolation protocols
                                - 📊 Monitor symptoms closely
                                - ⚠️ This is a screening tool, not a diagnostic tool
                                """)
                            elif predicted_class == "Viral Pneumonia":
                                st.info("""
                                - 👨‍⚕️ Consult a healthcare professional
                                - 💊 Follow prescribed treatment
                                - 💤 Rest and stay hydrated
                                """)
                            else:
                                st.success("""
                                - ✅ X-ray appears normal
                                - 🏥 Continue regular health check-ups
                                - 💪 Maintain healthy lifestyle
                                """)
                        else:
                            st.error("❌ Prediction failed. Please try again.")
                    
                    else:
                        error_msg = response.json().get('detail', 'Unknown error')
                        st.error(f"❌ Error (Status {response.status_code}): {error_msg}")
                
                except requests.exceptions.Timeout:
                    st.error("❌ Request timed out. The server is taking too long to respond.")
                    st.info("Try again in a few seconds. If the problem persists, restart the Colab notebook.")
                    
                except requests.exceptions.ConnectionError:
                    st.error("❌ Cannot connect to API. Please check:")
                    st.markdown("""
                    - 🔍 Is the Colab notebook still running?
                    - ✔️ Is the URL correct?
                    - 🔌 Try testing the connection again
                    """)
                    
                except requests.exceptions.JSONDecodeError:
                    st.error("❌ Invalid response from server. The API might not be running correctly.")
                    st.info("Try restarting the Colab notebook and getting a new ngrok URL.")
                    
                except Exception as e:
                    st.error(f"❌ Unexpected error: {str(e)}")
                    st.info("Please check the connection and try again.")
    
    elif not api_url:
        st.info("👈 Please enter the API URL in the sidebar and test the connection")
    elif not uploaded_file:
        st.info("👈 Please upload an X-ray image")

# Footer Section
st.markdown("---")
st.markdown("""
<div class='footer'>
    <p><strong>⚠️ Disclaimer:</strong> This tool is for educational and screening purposes only. 
    It should not replace professional medical diagnosis.</p>
    <p>Developed with ❤️ using Streamlit & TensorFlow</p>
</div>
""", unsafe_allow_html=True)