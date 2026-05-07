import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# ==========================================
# 1. Configuration & State Management
# ==========================================
st.set_page_config(
    page_title="PSB SecureWealth Twin",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State
if 'audit_log' not in st.session_state:
    st.session_state.audit_log = pd.DataFrame(columns=[
        "Timestamp", "Amount (₹)", "Device", "Location", "Asset Class", "Risk Score", "Decision", "Reason", "Agentic Reasoning"
    ])
if 'form_load_time' not in st.session_state:
    st.session_state.form_load_time = time.time()
if 'pq_crypto_enabled' not in st.session_state:
    st.session_state.pq_crypto_enabled = False
if 'tx_state' not in st.session_state:
    # States: 'form', 'otp_pending', 'success', 'duress', 'blocked'
    st.session_state.tx_state = 'form'
if 'tx_score' not in st.session_state:
    st.session_state.tx_score = 0
if 'tx_reasons' not in st.session_state:
    st.session_state.tx_reasons = []

# ==========================================
# 2. Custom CSS Injection (Minor Component Styling)
# ==========================================
st.markdown("""
    <style>
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        border-bottom: 2px solid #E2E8F0;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 4px 4px 0px 0px;
        gap: 1rem;
        padding-top: 10px;
        padding-bottom: 10px;
        color: #64748B;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        color: #167947 !important;
        border-bottom: 3px solid #167947 !important;
    }

    /* Cards and Containers */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    
    /* Alerts / Status */
    .alert-success {
        background-color: #ECFDF5;
        border-left: 4px solid #10B981;
        padding: 1rem;
        border-radius: 4px;
        color: #065F46;
        margin-top: 1rem;
    }
    .alert-warning {
        background-color: #FFFBEB;
        border-left: 4px solid #F59E0B;
        padding: 1rem;
        border-radius: 4px;
        color: #92400E;
        margin-top: 1rem;
    }
    .alert-danger {
        background-color: #FEF2F2;
        border-left: 4px solid #EF4444;
        padding: 1rem;
        border-radius: 4px;
        color: #991B1B;
        margin-top: 1rem;
    }
    
    /* Hidden Duress Warning */
    .duress-warning {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: #EF4444;
        color: white;
        text-align: center;
        padding: 10px;
        font-weight: bold;
        z-index: 9999;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. Sidebar (The App Shell)
# ==========================================
with st.sidebar:
    st.markdown("## 🏦 PSB SecureWealth Twin")
    st.markdown("---")
    
    # User Profile
    st.markdown("""
    <div style='background: rgba(255,255,255,0.1); padding: 15px; border-radius: 8px; margin-bottom: 20px;'>
        <h4 style='margin:0; color:#fff !important;'>👤 Prakhar Chandra</h4>
        <p style='margin:0; font-size: 0.8rem; color: #E2E8F0 !important;'>Customer ID: 882910</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Account Aggregator Status
    st.markdown("""
    <div style='margin-bottom: 20px;'>
        <strong style='color:#CFA550 !important;'>🔗 Account Aggregator</strong><br/>
        <span style='font-size:0.85rem;'>🟢 AA Sync Live: HDFC, SBI, Zerodha linked.</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Unified Data
    st.markdown("""
    <div style='margin-bottom: 30px;'>
        <strong style='color:#CFA550 !important;'>📂 Unified Data</strong><br/>
        <span style='font-size:0.85rem;'>14 Structured Accounts<br/>5 Unstructured PDFs Analyzed</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### ⚙️ Presenter Controls")
    historical_avg = st.slider("Historical Average Transaction (₹)", min_value=10000, max_value=500000, value=50000, step=10000)
    trusted_device = st.selectbox("Primary Trusted Device", ["iPhone 15", "OnePlus 9 Pro", "MacBook Air", "Windows PC"])
    baseline_loc = st.selectbox("Baseline Location", ["Noida", "Mumbai", "Delhi", "Bengaluru"])

# ==========================================
# 4. Main App Area & Tabs
# ==========================================
tab1, tab2, tab3 = st.tabs(["Dashboard", "Wealth Actions", "Security Audit"])

# ------------------------------------------
# Tab 1: Digital Wealth Intelligence Dashboard
# ------------------------------------------
with tab1:
    st.markdown("### Digital Wealth Intelligence Dashboard")
    
    # Top Row: Metric Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Net Worth", "₹12,50,000", "+5.2%")
    col2.metric("Monthly Savings", "₹25,000", "+2.1%")
    col3.metric("Risk Profile", "Moderate", "")
    
    # Middle Row: Chart
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("#### 12-Month Wealth Projection")
    # Generate some dummy data for the chart
    months = pd.date_range(start='1/1/2026', periods=12, freq='ME')
    wealth_data = pd.DataFrame({
        'Date': months,
        'Projected Wealth (₹)': np.linspace(1250000, 1450000, 12) + np.random.normal(0, 15000, 12)
    }).set_index('Date')
    st.line_chart(wealth_data, color="#CFA550")
    
    # Bottom Row: AI Twin Advisory
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("""
    <div style='background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 20px;'>
        <h4 style='color: #167947; margin-top: 0;'>🤖 AI Wealth Twin (Powered by GenAI)</h4>
        <p style='font-size: 1.1rem; color: #334155;'>
            <em>"Based on global inflation data and your high liquidity, moving 15% of your fixed deposits to mid-cap equities is advised to optimize returns."</em>
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.button("Execute Strategy")

# ------------------------------------------
# Tab 2: Wealth Protection Layer (Risk Engine)
# ------------------------------------------
with tab2:
    st.markdown("### Mandatory Wealth Protection Layer")
    st.write("Execute transactions with real-time AI security screening.")
    
    def reset_transaction():
        st.session_state.tx_state = 'form'
        st.session_state.form_load_time = time.time()
        st.session_state.tx_score = 0
        st.session_state.tx_reasons = []
        
    if st.session_state.tx_state == 'form':
        with st.container():
            st.markdown("<div style='padding:20px; border:1px solid #E2E8F0; border-radius:8px; background-color:#FFFFFF;'>", unsafe_allow_html=True)
            action_amount = st.number_input("Action Amount (₹)", min_value=0, value=0, step=1000)
            device_sig = st.selectbox("Device Signature", ["OnePlus 9 Pro", "MacBook Air", "Unknown Windows PC", "iPhone 15"])
            current_loc = st.selectbox("Current Location", ["Noida", "Mumbai", "Delhi", "Bengaluru", "Dubai", "London"])
            time_of_action = st.time_input("Time of Action", datetime.now().time())
            is_new_asset = st.checkbox("Is this a new asset class/first-time investment?")
            st.markdown("</div>", unsafe_allow_html=True)
            
            if st.button("Execute Action", type="primary", use_container_width=True):
                execute_time = time.time()
                time_taken = execute_time - st.session_state.form_load_time
                
                score = 0
                reasons = []
                agentic_reasoning = ""
                
                # Rule 1: Night Owl Anomaly (12:00 AM to 5:00 AM)
                if time_of_action >= datetime.strptime('00:00', '%H:%M').time() and time_of_action <= datetime.strptime('05:00', '%H:%M').time():
                    score += 40
                    reasons.append("Night Owl Anomaly: Transaction between 12 AM and 5 AM.")
                    
                # Rule 2: Volume Spike (> 3x Historical Average)
                if action_amount > (3 * historical_avg):
                    score += 35
                    reasons.append(f"Volume Spike: Amount (₹{action_amount}) exceeds 3x historical average.")
                    
                # Rule 3: Unverified Device
                if device_sig != trusted_device:
                    score += 20
                    reasons.append(f"Unverified Device: {device_sig} differs from trusted {trusted_device}.")
                    
                # Rule 4: Geo-Velocity Tracking
                if current_loc != baseline_loc:
                    if current_loc in ["Dubai", "London"]:
                        score += 50
                        reasons.append(f"Impossible Travel Velocity: Primary device was in {baseline_loc} 2 hours ago. Action from {current_loc} is physically impossible.")
                    else:
                        score += 15
                        reasons.append(f"Unusual Location: {current_loc} differs from baseline {baseline_loc}.")
                        
                # Rule 5: Novel Asset
                if is_new_asset:
                    score += 15
                    reasons.append("Novel Asset: First-time investment detected.")
                    
                # Rule 6: Rushed Execution (< 4 seconds)
                if time_taken < 4.0:
                    score += 20
                    reasons.append(f"Action executed unnaturally fast (<4s). High probability of coerced transaction.")
                
                # Determine state and logic
                st.session_state.tx_score = score
                st.session_state.tx_reasons = reasons
                
                decision = ""
                if score <= 30:
                    st.session_state.tx_state = 'success'
                    decision = "Approved"
                elif score <= 60:
                    st.session_state.tx_state = 'otp_pending'
                    decision = "Verification Required"
                else:
                    st.session_state.tx_state = 'blocked'
                    decision = "Blocked"
                    
                    # Generate Agentic AI Reasoning
                    amt_str = "Amount exceeds 3x standard deviation." if action_amount > 3*historical_avg else "Amount within baseline bounds."
                    dev_str = "Device footprint matches unknown node." if device_sig != trusted_device else "Device footprint verified."
                    loc_str = "Location velocity implies physically impossible travel pattern." if current_loc in ["Dubai", "London"] else "Location variation noted."
                    agentic_reasoning = f"Evaluating... {amt_str} {dev_str} {loc_str} Time bounds analyzed. Conclusion: High probability of Account Takeover or Social Engineering coercion. Blocking action to protect assets."

                # Log the transaction
                new_log = pd.DataFrame([{
                    "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "Amount (₹)": action_amount,
                    "Device": device_sig,
                    "Location": current_loc,
                    "Asset Class": "New" if is_new_asset else "Existing",
                    "Risk Score": score,
                    "Decision": decision,
                    "Reason": " | ".join(reasons) if reasons else "Normal behavioral baseline.",
                    "Agentic Reasoning": agentic_reasoning
                }])
                st.session_state.audit_log = pd.concat([new_log, st.session_state.audit_log]).head(5)
                st.rerun()

    elif st.session_state.tx_state == 'otp_pending':
        st.markdown(f"""
        <div class="alert-warning">
            <h4>⚠️ Just a moment... (Score: {st.session_state.tx_score})</h4>
            <p>We noticed this action is slightly unusual for your account. For your safety, please verify.</p>
            <ul>
                {''.join([f"<li>{r}</li>" for r in st.session_state.tx_reasons])}
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        otp_val = st.text_input("Enter 6-digit OTP sent to your registered device:")
        if st.button("Verify OTP", type="primary"):
            with st.spinner("Verifying cryptographic signature..."):
                time.sleep(1)
            
            if otp_val == "999999":
                st.session_state.tx_state = 'duress'
            else:
                st.session_state.tx_state = 'success'
            st.rerun()
            
        st.button("Cancel", on_click=reset_transaction)
        
    elif st.session_state.tx_state == 'success':
        st.markdown(f"""
        <div class="alert-success">
            <h4>✅ Identity Verified. Transaction Executed Successfully.</h4>
            <p>Your action has been recorded securely.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("New Transaction", on_click=reset_transaction, type="primary")
        
    elif st.session_state.tx_state == 'duress':
        # Show Fake Success to fool fraudster
        st.markdown(f"""
        <div class="alert-success">
            <h4>✅ Identity Verified. Transaction Executed Successfully.</h4>
            <p>Your action has been recorded securely.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Hidden Real Action
        st.markdown("""
        <div class="duress-warning">
            🚨 DURESS PIN DETECTED. Transaction Silently Blocked. Local Police and RM alerted.
        </div>
        """, unsafe_allow_html=True)
        st.button("New Transaction", on_click=reset_transaction, type="primary")

    elif st.session_state.tx_state == 'blocked':
        st.markdown(f"""
        <div class="alert-danger">
            <h4>🚫 Action Temporarily Paused (Score: {st.session_state.tx_score})</h4>
            <p>To protect your wealth from potential unauthorized access, this transaction requires Relationship Manager approval.</p>
            <ul>
                {''.join([f"<li>{r}</li>" for r in st.session_state.tx_reasons])}
            </ul>
        </div>
        """, unsafe_allow_html=True)
        st.button("Reset / New Transaction", on_click=reset_transaction)

# ------------------------------------------
# Tab 3: System Architecture & Compliance
# ------------------------------------------
with tab3:
    st.markdown("### System Architecture & Compliance")
    
    st.markdown("#### Explainable AI Audit Log")
    st.write("Real-time view of recent transaction evaluations and risk engine scoring.")
    
    # Display the basic dataframe
    display_df = st.session_state.audit_log.drop(columns=["Agentic Reasoning"])
    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )
    
    # Display Agentic AI Reasoning for blocked transactions
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("#### 🤖 Agentic AI Reasoning Chain")
    st.write("Transparent insight into the decision-making process of the security engine.")
    
    blocked_logs = st.session_state.audit_log[st.session_state.audit_log["Decision"] == "Blocked"]
    if not blocked_logs.empty:
        for idx, row in blocked_logs.iterrows():
            st.markdown(f"**Transaction at {row['Timestamp']} (Score: {row['Risk Score']})**")
            st.code(row['Agentic Reasoning'], language="markdown")
    else:
        st.info("No blocked transactions to analyze yet.")
    
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("#### Crypto-Agility Communication Framework")
    st.markdown("""
    <div style='background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 20px;'>
        <p style='color: #64748B; font-size: 0.95rem;'>
            Transition communication layer to support quantum-resistant cryptographic algorithms dynamically.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    toggle_pq = st.toggle("Enable Post-Quantum Cryptography Layer", value=st.session_state.pq_crypto_enabled)
    
    if toggle_pq != st.session_state.pq_crypto_enabled:
        st.session_state.pq_crypto_enabled = toggle_pq
        if toggle_pq:
            with st.spinner("Handshaking with Post-Quantum Nodes..."):
                time.sleep(1.5)
            st.toast("✅ Communication framework shifted to Quantum-Resistant algorithms.")
        st.rerun()

    if st.session_state.pq_crypto_enabled:
        with st.expander("🔐 Quantum-Resistant Connection Established", expanded=True):
            st.code("""[Algorithm: CRYSTALS-Kyber] | [Key Size: 1024-bit] | [Status: Active]
Traffic is now protected against "Store Now, Decrypt Later" quantum attacks.""", language="markdown")
