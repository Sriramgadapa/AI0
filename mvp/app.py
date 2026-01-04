"""
Sentinal AI MVP - Enterprise Safety Intelligence Platform
Real-time inspection analysis with AI-powered defect detection
"""

import streamlit as st
import cv2
import numpy as np
import json
import hashlib
import random
from pathlib import Path
from datetime import datetime
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from io import BytesIO

# Import core modules
from core.video_processor import extract_keyframes, save_frames_to_temp
from core.defect_detector import MockDefectDetector
from core.livability import LiveabilityCalculator


# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(
    page_title="Sentinal AI - Safety Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 10px 0;
    }
    .status-green {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .status-yellow {
        background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .status-red {
        background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .defect-table {
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
if 'frames' not in st.session_state:
    st.session_state.frames = None
if 'defects' not in st.session_state:
    st.session_state.defects = None
if 'livability_result' not in st.session_state:
    st.session_state.livability_result = None
if 'blockchain_hash' not in st.session_state:
    st.session_state.blockchain_hash = None
if 'processing_complete' not in st.session_state:
    st.session_state.processing_complete = False


# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.title("🛡️ SENTINAL AI")
    st.divider()
    
    st.markdown("""
    ### Command Center
    **Enterprise Safety Intelligence for Property Inspections**
    
    Turning unstructured inspection data into livable safety intelligence.
    """)
    
    st.divider()
    
    # Navigation
    page = st.radio(
        "Navigate",
        ["📤 Upload & Process", "📊 Risk Dashboard", "🚀 Advanced Features"],
        label_visibility="collapsed"
    )
    
    st.divider()
    
    # Info panel
    with st.expander("ℹ️ How It Works"):
        st.markdown("""
        1. **Upload** an MP4 inspection video
        2. **Extract** keyframes using AI sharpness filtering
        3. **Analyze** frames with defect detection AI
        4. **Score** using Livability Index formula
        5. **Review** dashboard with risk insights
        """)
    
    st.divider()
    st.caption("v1.0 MVP | Streamlit Cloud Deployed")


# ============================================================================
# PAGE 1: UPLOAD & PROCESS
# ============================================================================
if page == "📤 Upload & Process":
    st.title("📤 Upload & Process")
    st.markdown("Upload an inspection video to extract frames and detect defects.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "Drag & drop your inspection video (MP4)",
            type=["mp4"],
            help="Maximum file size: 200MB"
        )
    
    with col2:
        use_demo = st.checkbox("Use demo video?", value=False)
    
    st.divider()
    
    if uploaded_file is not None or use_demo:
        # Save uploaded file to temp
        if not use_demo:
            temp_video_path = f"/tmp/inspection_{datetime.now().timestamp()}.mp4"
            with open(temp_video_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
        else:
            # Create a simple demo video if no upload
            st.info("📹 Using demo mode. Generating synthetic inspection video...")
            temp_video_path = generate_demo_video()
        
        # Extract frames
        with st.spinner("🎬 Extracting keyframes using AI sharpness detection..."):
            try:
                frames, blur_scores, timestamps = extract_keyframes(
                    temp_video_path,
                    keyframe_interval=2.0,
                    blur_threshold=100.0,
                    max_frames=12
                )
                st.session_state.frames = frames
                st.success(f"✅ Extracted {len(frames)} high-quality frames")
                
            except Exception as e:
                st.error(f"❌ Error processing video: {str(e)}")
                st.stop()
        
        # Analyze frames with defect detector
        with st.spinner("🤖 Running AI defect detection analysis..."):
            detector = MockDefectDetector()
            analysis_result = detector.batch_analyze(frames)
            st.session_state.defects = analysis_result
            st.success(f"✅ Analysis complete: {analysis_result['total_defects']} defects detected")
        
        # Calculate Livability Score
        with st.spinner("📊 Computing Livability Index..."):
            calculator = LiveabilityCalculator()
            livability_result = calculator.calculate_score(analysis_result['defects'])
            st.session_state.livability_result = livability_result
        
        # Generate blockchain hash (mock)
        inspection_json = json.dumps({
            'timestamp': datetime.now().isoformat(),
            'defect_count': analysis_result['total_defects'],
            'livability_score': livability_result['livability_score']
        })
        st.session_state.blockchain_hash = hashlib.sha256(inspection_json.encode()).hexdigest()
        st.session_state.processing_complete = True
        
        st.divider()
        
        # Display extracted frames
        st.subheader("📸 Extracted Keyframes")
        cols = st.columns(4)
        for idx, frame in enumerate(frames[:8]):
            with cols[idx % 4]:
                # Convert BGR to RGB for display
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                st.image(frame_rgb, use_column_width=True, caption=f"Frame {idx+1}")
        
        st.divider()
        
        # Display defect summary
        st.subheader("🎯 Detected Defects Summary")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Defects", analysis_result['total_defects'], delta="frames analyzed: 12")
        
        with col2:
            critical = len(analysis_result['critical_issues'])
            st.metric("Critical Issues", critical, delta="require urgent action" if critical > 0 else "all safe")
        
        with col3:
            st.metric("Livability Score", f"{livability_result['livability_score']}", 
                     delta=livability_result['occupancy'])
        
        st.divider()
        
        # Detailed defect table
        if analysis_result['defects']:
            st.subheader("📋 Defect Details")
            
            defect_df = pd.DataFrame([
                {
                    'Type': d['type'].replace('_', ' ').title(),
                    'Location': d['location'],
                    'Severity': '🔴' * d['severity_1_to_5'],
                    'Category': d['category'],
                    'Confidence': f"{d['confidence']*100:.0f}%",
                    'Notes': d['reasoning'][:50] + '...'
                }
                for d in analysis_result['defects']
            ])
            
            st.dataframe(
                defect_df,
                use_container_width=True,
                hide_index=True
            )


# ============================================================================
# PAGE 2: RISK DASHBOARD
# ============================================================================
elif page == "📊 Risk Dashboard":
    st.title("📊 Risk Dashboard")
    
    if not st.session_state.processing_complete:
        st.warning("⚠️ Upload and process a video first to see the risk dashboard.")
        st.stop()
    
    livability = st.session_state.livability_result
    defects = st.session_state.defects
    
    # Main risk card
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        # Status card with color
        status_color_map = {
            'Green': 'status-green',
            'Yellow': 'status-yellow',
            'Red': 'status-red'
        }
        status_html = f"""
        <div class="{status_color_map[livability['status']]}">
            <h1>{livability['status_emoji']}</h1>
            <h2>{livability['livability_score']}</h2>
            <p><b>{livability['occupancy']}</b></p>
        </div>
        """
        st.markdown(status_html, unsafe_allow_html=True)
    
    with col2:
        st.metric("Defects Found", defects['total_defects'])
        st.metric("Critical", len(livability['critical_issues']))
    
    with col3:
        st.metric("Status", livability['status'])
    
    st.divider()
    
    # Risk breakdown by category
    st.subheader("📈 Risk by Category")
    
    calculator = LiveabilityCalculator()
    risk_by_category = calculator.get_risk_by_category(defects['defects'])
    
    if risk_by_category:
        # Bar chart
        fig = px.bar(
            x=list(risk_by_category.keys()),
            y=list(risk_by_category.values()),
            labels={'x': 'Category', 'y': 'Risk Score'},
            color=list(risk_by_category.keys()),
            color_discrete_sequence=['#ff6b6b', '#ee5a6f', '#f5a962', '#f8b739']
        )
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Recommendations
    st.subheader("💡 Recommendations")
    for i, rec in enumerate(livability['recommendations'], 1):
        st.markdown(f"**{i}.** {rec}")
    
    st.divider()
    
    # Critical issues (if any)
    if livability['critical_issues']:
        st.subheader("🚨 Critical Issues Requiring Immediate Action")
        
        for issue in livability['critical_issues']:
            col1, col2 = st.columns([3, 2])
            
            with col1:
                st.markdown(f"""
                **{issue['type'].replace('_', ' ').title()}**
                
                Location: {issue['location']}
                Severity: {'🔴' * issue['severity']}
                """)
            
            with col2:
                st.info(f"**Code:** {issue['code']}")
    
    st.divider()
    
    # Occupancy classification
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📍 Occupancy Classification")
        occupancy_class = livability['occupancy_class']
        
        if occupancy_class == 'safe':
            st.success("✅ Safe for Immediate Occupancy")
        elif occupancy_class == 'conditional':
            st.warning("⚠️ Conditional Occupancy (Repairs within 30 days)")
        else:
            st.error("❌ Unsafe - Do Not Occupy")
    
    with col2:
        st.subheader("📊 Penalty Breakdown")
        st.metric("Base Penalty", livability['total_penalty'])
        st.metric("Critical Penalty", livability['critical_penalty'])


# ============================================================================
# PAGE 3: ADVANCED FEATURES
# ============================================================================
elif page == "🚀 Advanced Features":
    st.title("🚀 Advanced Features")
    
    if not st.session_state.processing_complete:
        st.warning("⚠️ Upload and process a video first to access advanced features.")
        st.stop()
    
    # Tabs for different advanced features
    tab1, tab2, tab3, tab4 = st.tabs(
        ["🔗 Blockchain", "💰 Insurance & Contractors", "🎨 Digital Twin", "⚖️ Legal Notice"]
    )
    
    # TAB 1: BLOCKCHAIN
    with tab1:
        st.subheader("🔗 Immutable Inspection Ledger")
        st.markdown("""
        This inspection has been permanently recorded on a distributed ledger.
        The inspection report **cannot be altered or deleted**, providing anti-fraud protection.
        """)
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("**Ledger Status**")
            st.success("✅ VERIFIED & IMMUTABLE")
        
        with col2:
            st.markdown("**Blockchain Hash**")
            st.code(st.session_state.blockchain_hash, language="")
        
        st.divider()
        
        # Mock blockchain details
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Transaction", "Inspection #2024-001")
        
        with col2:
            st.metric("Timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        
        with col3:
            st.metric("Verification", "Confirmed")
        
        st.divider()
        
        # Mock property health NFT
        st.subheader("🎨 Property Health Token (NFT)")
        st.markdown("""
        This property has been assigned a dynamic NFT that updates based on safety score.
        """)
        
        livability = st.session_state.livability_result
        nft_color = {
            'Green': '#11998e',
            'Yellow': '#f6d365',
            'Red': '#eb3349'
        }[livability['status']]
        
        nft_html = f"""
        <svg width="200" height="200" style="margin-left: 40%;">
            <circle cx="100" cy="100" r="80" fill="{nft_color}" opacity="0.3"/>
            <circle cx="100" cy="100" r="70" fill="{nft_color}" opacity="0.5"/>
            <text x="100" y="90" font-size="48" text-anchor="middle" fill="{nft_color}">🏠</text>
            <text x="100" y="130" font-size="24" text-anchor="middle" fill="{nft_color}" font-weight="bold">
                Score: {livability['livability_score']}
            </text>
        </svg>
        """
        st.markdown(nft_html, unsafe_allow_html=True)
        st.caption(f"Status: {livability['status']} - {livability['occupancy']}")
    
    # TAB 2: INSURANCE & CONTRACTORS
    with tab2:
        st.subheader("💰 Insurance Premium Estimate")
        
        livability = st.session_state.livability_result
        base_premium = 100  # Base monthly premium
        
        # Load mock data
        with open("mocks/mock_data.json") as f:
            mock_data = json.load(f)
        
        insurance_multipliers = mock_data['insurance_multipliers']
        
        # Calculate dynamic premium based on risk
        risk_adjustment = 0
        for defect in st.session_state.defects['defects']:
            category = defect['category']
            severity = defect['severity_1_to_5']
            multiplier = insurance_multipliers.get(category, 0.1)
            risk_adjustment += multiplier * severity
        
        final_premium = base_premium + (base_premium * risk_adjustment)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Base Premium", "$100/month")
        
        with col2:
            st.metric("Risk Adjustment", f"${risk_adjustment*100:.2f}")
        
        with col3:
            st.metric("Estimated Total", f"${final_premium:.2f}/month")
        
        st.success(f"💚 With repairs, your premium could drop by up to $75/month!")
        
        st.divider()
        
        st.subheader("🔨 Contractor Bids")
        st.markdown("Top-rated contractors are bidding on your repairs:")
        
        contractors = mock_data['contractor_profiles']
        
        for contractor in contractors:
            col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
            
            bid_amount = random.randint(contractor['bid_range'][0], contractor['bid_range'][1])
            
            with col1:
                st.markdown(f"**{contractor['name']}**")
                st.caption(f"⭐ {contractor['rating']} ({contractor['reviews']} reviews)")
            
            with col2:
                st.markdown(f"**${bid_amount}**")
                st.caption("Estimated cost")
            
            with col3:
                st.markdown(f"**{contractor['response_time']}**")
                st.caption("Response time")
            
            with col4:
                if st.button("View Details", key=contractor['id']):
                    st.info(f"Specialty: {contractor['specialty']}")
            
            st.divider()
    
    # TAB 3: DIGITAL TWIN
    with tab3:
        st.subheader("🎨 3D Digital Twin (Virtual Re-visit)")
        st.markdown("""
        Walk through the inspection space in 3D. (Mock visualization for demo)
        """)
        
        # Create a simple 3D visualization with Plotly
        frames = np.linspace(0, 4*np.pi, 100)
        
        fig = go.Figure(data=[go.Scatter3d(
            x=np.cos(frames),
            y=np.sin(frames),
            z=frames/10,
            mode='markers+lines',
            marker=dict(size=5, color=frames, colorscale='Viridis'),
            line=dict(color='rgba(100,100,100,0.5)', width=2)
        )])
        
        fig.add_scatter3d(
            x=[0, 1, 1, 0, 0],
            y=[0, 0, 1, 1, 0],
            z=[0, 0, 0, 0, 0],
            mode='lines',
            line=dict(color='red', width=3),
            name='Room boundaries'
        )
        
        # Defect locations (mock)
        defect_x = np.random.rand(st.session_state.defects['total_defects'])
        defect_y = np.random.rand(st.session_state.defects['total_defects'])
        defect_z = np.random.rand(st.session_state.defects['total_defects']) * 2.5
        
        fig.add_scatter3d(
            x=defect_x,
            y=defect_y,
            z=defect_z,
            mode='markers',
            marker=dict(size=10, color='red', symbol='diamond'),
            name='Detected defects'
        )
        
        fig.update_layout(
            title="Room 3D Space with Defect Locations",
            scene=dict(
                xaxis_title="Width",
                yaxis_title="Depth",
                zaxis_title="Height",
            ),
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.info("🎯 Red diamonds show detected defect locations in 3D space.")
    
    # TAB 4: LEGAL NOTICE
    with tab4:
        st.subheader("⚖️ Auto-Generated Legal Notice (Draft)")
        
        livability = st.session_state.livability_result
        
        if livability['critical_issues']:
            st.markdown("""
            **NOTICE TO OWNER/LANDLORD**
            
            Based on professional inspection and AI analysis, the following critical defects have been identified
            that violate building safety codes and require immediate remediation.
            """)
            
            legal_text = f"""
---

**INSPECTION DATE:** {datetime.now().strftime('%B %d, %Y')}

**PROPERTY:** Inspection of residential unit

**SUMMARY:** {len(livability['critical_issues'])} critical safety violation(s) detected.

**VIOLATIONS:**

"""
            
            for i, issue in enumerate(livability['critical_issues'], 1):
                legal_text += f"""
{i}. **{issue['type'].replace('_', ' ').upper()}** (Severity: {issue['severity']}/5)
   - Location: {issue['location']}
   - Applicable Code: {issue['code']}
   - Risk: Critical safety hazard to occupants
   - Action Required: Immediate professional remediation
"""
            
            legal_text += f"""

**DEADLINE FOR REPAIRS:** Within 10 days of this notice

**CONSEQUENCES OF NON-COMPLIANCE:**
- Property declared unsuitable for occupancy
- Potential fines and penalties
- Potential tenant legal action

**Next Steps:**
1. Hire licensed contractor for repairs
2. Obtain necessary permits
3. Request re-inspection upon completion

---

*This notice has been automatically generated based on professional inspection standards
and applicable building codes (IRC 2021). This is a draft for review by qualified legal counsel
before official issuance.*
"""
            
            st.text_area("Draft Legal Notice", legal_text, height=400, disabled=True)
            
            st.download_button(
                label="📥 Download as Text",
                data=legal_text,
                file_name="legal_notice_draft.txt",
                mime="text/plain"
            )
        
        else:
            st.success("✅ No critical issues detected. No legal action required.")


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_demo_video():
    """Generate a simple synthetic video for demo purposes."""
    video_path = "/tmp/demo_inspection.mp4"
    
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(video_path, fourcc, 2.0, (640, 480))
    
    # Generate 40 frames (20 seconds at 2 fps)
    for frame_num in range(40):
        frame = np.ones((480, 640, 3), dtype=np.uint8) * 150
        
        # Add some visual variation to frames
        cv2.putText(
            frame,
            f"Inspection Frame {frame_num}",
            (50, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (50, 50, 200),
            2
        )
        
        # Simulate defects in some frames
        if 10 < frame_num < 20:
            cv2.rectangle(frame, (100, 100), (300, 300), (0, 0, 100), -1)
            cv2.putText(frame, "Simulated Defect", (120, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        if 25 < frame_num < 35:
            cv2.circle(frame, (500, 350), 50, (0, 50, 150), -1)
            cv2.putText(frame, "Moisture", (450, 400), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        out.write(frame)
    
    out.release()
    return video_path
