import streamlit as st
from src.retriever import retrieve

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="BIS Engine", page_icon="", layout="wide")

# -------------------------------
# CUSTOM DARK GRADIENT CSS
# -------------------------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 50%, #1a1a2e 100%);
    color: white;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #1a1a2e 0%, #0f0f1e 50%, #1a1a2e 100%);
}

/* Hero Section */
.hero-badge {
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid #4a9eff;
    color: #4a9eff;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    display: inline-block;
    margin-bottom: 20px;
}

.hero-title {
    font-size: 48px;
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 16px;
}

.hero-title .bis {
    color: white;
}

.hero-title .engine {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    color: rgba(255, 255, 255, 0.7);
    font-size: 18px;
    margin-bottom: 40px;
}

/* Input Section */
.input-section {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    padding: 24px;
    backdrop-filter: blur(10px);
}

.input-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 8px;
}

.input-header h3 {
    color: white;
    font-size: 20px;
    font-weight: 600;
    margin: 0;
}

.input-header .icon {
    width: 24px;
    height: 24px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.input-subtitle {
    color: rgba(255, 255, 255, 0.6);
    font-size: 14px;
    margin-bottom: 20px;
}

/* Text Input */
.stTextArea > div > div > textarea {
    background: rgba(255, 255, 255, 0.12) !important;
    color: white !important;
    border: 2px solid rgba(255, 255, 255, 0.3) !important;
    border-radius: 12px !important;
    font-size: 16px !important;
    padding: 16px !important;
    transition: all 0.3s ease !important;
    opacity: 1 !important;
}

.stTextArea > div > div > textarea:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2) !important;
    background: rgba(255, 255, 255, 0.15) !important;
}

.stTextArea > div > div > textarea::placeholder {
    color: rgba(255, 255, 255, 0.6) !important;
}

/* Example Buttons */
.example-label {
    color: rgba(255, 255, 255, 0.8);
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.example-button {
    background: rgba(255, 255, 255, 0.1);
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 14px;
    margin: 4px;
    cursor: pointer;
    transition: all 0.3s ease;
    display: inline-block;
}

.example-button:hover {
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.3), rgba(118, 75, 162, 0.3));
    border-color: rgba(102, 126, 234, 0.5);
    transform: translateY(-3px) scale(1.05);
    box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
}

/* Submit Button */
.submit-button {
    background: linear-gradient(90deg, #4a9eff 0%, #667eea 50%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 16px 32px;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 20px;
    position: relative;
    overflow: hidden;
}

.submit-button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
    transition: left 0.5s ease;
}

.submit-button:hover::before {
    left: 100%;
}

.submit-button:hover {
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 12px 32px rgba(102, 126, 234, 0.4);
    background: linear-gradient(90deg, #5aa5ff 0%, #7688ea 50%, #8659c2 100%);
}

.enter-tip {
    color: rgba(255, 255, 255, 0.5);
    font-size: 12px;
    margin-top: 8px;
}

.enter-tip kbd {
    background: rgba(255, 255, 255, 0.1);
    padding: 2px 6px;
    border-radius: 4px;
    font-family: monospace;
}

/* Results Section */
.results-header {
    margin-bottom: 24px;
}

.results-title {
    color: rgba(255, 255, 255, 0.8);
    font-size: 14px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.results-query {
    color: white;
    font-size: 20px;
    font-weight: 700;
    margin-top: 4px;
}

.reasoning-toggle {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 16px;
}

.toggle-switch {
    position: relative;
    width: 48px;
    height: 24px;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 12px;
    cursor: pointer;
    transition: background 0.3s ease;
}

.toggle-switch.active {
    background: #667eea;
}

.toggle-switch::after {
    content: '';
    position: absolute;
    top: 2px;
    left: 2px;
    width: 20px;
    height: 20px;
    background: white;
    border-radius: 50%;
    transition: transform 0.3s ease;
}

.toggle-switch.active::after {
    transform: translateX(24px);
}

/* Result Cards */
.result-card {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 16px;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
    cursor: pointer;
}

.result-card:hover {
    transform: translateY(-6px) scale(1.01);
    box-shadow: 0 16px 40px rgba(102, 126, 234, 0.25);
    border-color: rgba(102, 126, 234, 0.5);
    background: rgba(255, 255, 255, 0.08);
}

.result-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: linear-gradient(90deg, #4a9eff 0%, #667eea 50%, #764ba2 100%);
    opacity: 0;
    transition: opacity 0.3s ease;
}

.result-card:hover::before {
    opacity: 1;
}

.result-number {
    width: 32px;
    height: 32px;
    background: linear-gradient(135deg, #4a9eff 0%, #667eea 100%);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-weight: 700;
    font-size: 14px;
    margin-bottom: 12px;
}

.result-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 12px;
}

.result-id {
    color: #4a9eff;
    font-size: 14px;
    font-weight: 600;
}

.result-category {
    background: rgba(74, 158, 255, 0.2);
    color: #4a9eff;
    padding: 4px 8px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 500;
}

.result-title {
    color: white;
    font-size: 16px;
    font-weight: 600;
    margin-bottom: 8px;
    line-height: 1.4;
}

.result-confidence {
    color: #4a9eff;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 8px;
}

.result-description {
    color: rgba(255, 255, 255, 0.7);
    font-size: 14px;
    line-height: 1.5;
    margin-bottom: 12px;
}

.confidence-bar {
    height: 4px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 2px;
    overflow: hidden;
    margin-bottom: 12px;
}

.confidence-fill {
    height: 100%;
    background: linear-gradient(90deg, #4a9eff 0%, #667eea 50%, #764ba2 100%);
    border-radius: 2px;
    transition: width 0.5s ease;
}

.ai-reasoning {
    color: rgba(255, 255, 255, 0.6);
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 4px;
    transition: all 0.3s ease;
    padding: 4px 8px;
    border-radius: 6px;
    margin-top: 8px;
}

.ai-reasoning:hover {
    color: #4a9eff;
    background: rgba(74, 158, 255, 0.1);
    transform: translateX(2px);
}

/* Statistics Cards */
.stats-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
    margin-top: 40px;
}

.stat-card {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    transition: all 0.3s ease;
    cursor: pointer;
    position: relative;
    overflow: hidden;
}

.stat-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
    opacity: 0;
    transition: opacity 0.3s ease;
}

.stat-card:hover::before {
    opacity: 1;
}

.stat-card:hover {
    transform: translateY(-6px) scale(1.03);
    box-shadow: 0 12px 30px rgba(102, 126, 234, 0.2);
    border-color: rgba(102, 126, 234, 0.4);
}

.stat-card:hover .stat-number {
    transform: scale(1.1);
    color: #667eea;
}

.stat-number {
    color: #4a9eff;
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 8px;
}

.stat-label {
    color: rgba(255, 255, 255, 0.7);
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Hide default streamlit elements */
.stSelectbox, .stTextInput {
    visibility: hidden;
    height: 0;
    margin: 0;
    padding: 0;
}

.stSpinner > div {
    border-top-color: #667eea;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# HERO SECTION
# -------------------------------
st.markdown("""
<div class="hero-badge">AI ASSISTANT FOR INDIAN MSEs</div>
<div class="hero-title">
    <span class="bis">BIS Standards</span> <span class="engine">Recommendation Engine</span>
</div>
<div class="hero-subtitle">Smart retrieval + AI reranking for Indian manufacturing standards</div>
""", unsafe_allow_html=True)

# -------------------------------
# MAIN LAYOUT
# -------------------------------
col_left, col_right = st.columns([1, 1])

# -------------------------------
# LEFT COLUMN - INPUT SECTION
# -------------------------------
with col_left:
    st.markdown("""
    <div class="input-section">
        <div class="input-header">
            <div class="icon">📋</div>
            <h3>Describe your product</h3>
        </div>
        <div class="input-subtitle">The more specific, the better the recommendation.</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Hidden category selector for backend functionality
    category = st.selectbox("Category", ["all", "cement", "concrete"], label_visibility="hidden")
    
    # Text input with custom styling
    query = st.text_area("", placeholder="LED Lighting", height=120, label_visibility="collapsed")
    
    # Example buttons
    st.markdown('<div class="example-label">TRY AN EXAMPLE</div>', unsafe_allow_html=True)
    
    examples = ["Cement", "Structural Steel", "Concrete", "Aggregates", "Drinking Water Pipes", "Electrical Cables", "LED Lighting", "Helmets"]
    
    example_cols = st.columns(4)
    for i, example in enumerate(examples):
        with example_cols[i % 4]:
            if st.button(example, key=f"example_{i}", use_container_width=True):
                query = example
                st.rerun()
    
    # Submit button
    submit_clicked = st.button("✈️ Get Standards", use_container_width=True, type="primary")
    
    st.markdown('<div class="enter-tip">Tip: press <kbd>Enter</kbd> to submit</div>', unsafe_allow_html=True)

# -------------------------------
# RIGHT COLUMN
# -------------------------------
with col_right:
    if 'query' not in st.session_state:
        st.session_state.query = ""

    if query or (st.session_state.query and not query):
        current_query = query if query else st.session_state.query

        if query:
            st.session_state.query = query

        with st.spinner("Fetching best standards..."):
            results, latency = retrieve(current_query)

        # ✅ FIX 1: f-string added
        st.markdown(f"""
        <div class="results-header">
            <div class="results-title">RECOMMENDATIONS FOR</div>
            <div class="results-query">"{current_query}"</div>
        </div>
        """, unsafe_allow_html=True)

        show_reasoning = st.checkbox("Show reasoning", value=False)

        if not results:
            st.warning("No results found. Try different keywords.")
        else:
            # ✅ FIX 3: remove duplicates
            seen_ids = set()
            filtered_results = []
            for r in results:
                key = r["id"].replace(" ", "")
                if key not in seen_ids:
                    seen_ids.add(key)
                    filtered_results.append(r)

            for i, r in enumerate(filtered_results):

                # ✅ FIX 2: clamp confidence
                confidence = int(max(0, min(r["score"], 1)) * 100)

                reasons = []
                if "cement" in current_query.lower() and "cement" in r["text"].lower():
                    reasons.append("cement match")
                if "road" in current_query.lower():
                    reasons.append("construction relevance")
                if r["score"] > 0.6:
                    reasons.append("high semantic similarity")

                reason_text = ", ".join(reasons) if reasons else "general relevance"

                st.markdown(f"""
                <div class="result-card">
                    <div class="result-number">{i+1}</div>
                    <div class="result-header">
                        <div class="result-id">{r['id']}</div>
                        <div class="result-category">{r.get('category','other')}</div>
                    </div>
                    <div class="result-title">{r['text'][:100]}...</div>
                    <div class="result-confidence">{confidence}% CONFIDENCE</div>
                    <div class="result-description">{r["text"][:300]}...</div>
                    <div class="confidence-bar">
                        <div class="confidence-fill" style="width: {confidence}%"></div>
                    </div>
                    <div class="ai-reasoning">
                        AI REASONING {"▼" if show_reasoning else "▶"}
                    </div>
                    {f'<div style="color: rgba(255,255,255,0.6); font-size:12px; margin-top:8px;">{reason_text}</div>' if show_reasoning else ''}
                </div>
                """, unsafe_allow_html=True)
    else:
        # Empty state
        st.markdown("""
        <div style="text-align: center; padding: 60px 20px; color: rgba(255, 255, 255, 0.4);">
            <div style="font-size: 48px; margin-bottom: 16px;">🔍</div>
            <div style="font-size: 18px; font-weight: 600; margin-bottom: 8px;">No standards yet</div>
            <div style="font-size: 14px;">Enter a product description to get recommendations</div>
        </div>
        """, unsafe_allow_html=True)

# -------------------------------
# STATS
# -------------------------------
st.markdown("""
<div class="stats-container">
    <div class="stat-card">
        <div class="stat-number">22,000+</div>
        <div class="stat-label">BIS Standards Indexed</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">&lt;2s</div>
        <div class="stat-label">Avg. Response Time</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">40+</div>
        <div class="stat-label">MSE Sectors Covered</div>
    </div>
</div>
""", unsafe_allow_html=True)