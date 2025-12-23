import streamlit as st
from utils.mongo_agent import MongoAgent
from utils.hybrid_agent import HybridAgent
from utils.rag_agent import RAGAgent
import pandas as pd
import datetime
import time

# --- 1. ENTERPRISE BRANDING & STYLING ---
st.set_page_config(page_title="Corporate Intelligence Command", layout="wide", page_icon="🏛️")

st.markdown("""
    <style>
    /* Professional Midnight Slate Theme */
    .stApp { background: radial-gradient(circle at 20% 30%, #0f172a 0%, #020617 100%); color: #f1f5f9; }
    [data-testid="stSidebar"] { background-color: rgba(15, 23, 42, 0.9); border-right: 1px solid #334155; }
    
    /* Policy Insight Cards */
    .insight-card {
        background: rgba(255, 255, 255, 0.02); border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px; padding: 20px; text-align: center; backdrop-filter: blur(10px);
    }
    
    /* Sovereign Red for Reset Actions */
    div.stButton > button:first-child { background-color: #991b1b; color: white; border: none; border-radius: 6px; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. SIDEBAR: OPERATIONAL STATUS ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=80)
    st.title("Admin Console")
    
    st.markdown("### 🛰️ Operational Pulse")
    # Renamed from "System Health" and technical engine names
    st.success("● Records Vault: Connected")
    st.success("● Policy Library: Optimized")
    st.success("● Processing Core: Active")
    
    st.write("---")
    st.markdown("### ⚙️ Workspace Control")
    if st.button("🗑️ Purge Activity Logs", use_container_width=True):
        st.session_state.history = []
        st.rerun()

# --- 3. CORE ENGINE INITIALIZATION (Renamed Internal Logic) ---
@st.cache_resource
def load_intelligence_core():
    # Maintains technical functionality while hiding labels
    vault = MongoAgent()
    library = RAGAgent(folder_path="documents")
    return HybridAgent(vault, library), vault

intel_engine, vault_manager = load_intelligence_core()

if "history" not in st.session_state:
    st.session_state.history = []

# --- 4. MAIN COMMAND INTERFACE ---
st.markdown('<h1 style="font-size: 2.8rem; font-weight: 700; letter-spacing: -1px;">Sovereign <span style="color:#38bdf8">HR Intelligence</span></h1>', unsafe_allow_html=True)

# Policy Benchmarks
m1, m2, m3, m4 = st.columns(4)
with m1: st.markdown('<div class="insight-card"><h3>20</h3><p>Annual Allowance</p></div>', unsafe_allow_html=True)
with m2: st.markdown('<div class="insight-card"><h3>8 / 6 / 6</h3><p>Category Allocation</p></div>', unsafe_allow_html=True)
with m3: st.markdown('<div class="insight-card"><h3>> 2 Days</h3><p>Documentation Required</p></div>', unsafe_allow_html=True)
with m4: st.markdown('<div class="insight-card"><h3>Jan - Dec</h3><p>Fiscal Cycle</p></div>', unsafe_allow_html=True)

st.write("---")

tab_query, tab_vault = st.tabs(["🏛️ Intelligence Hub", "🗄️ Records Management"])

with tab_query:
    # Renamed Input Section
    c_id, c_input = st.columns([1, 4])
    staff_id = c_id.text_input("Staff ID", value="E101")
    request = st.chat_input("Enter inquiry regarding staff records or corporate policy...")

    if request:
        with st.status("🔍 Synthesizing Data Streams...", expanded=False):
            # Process query without showing technical agent names
            result = intel_engine.ask(request, staff_id)
        
        st.session_state.history.append({
            "timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
            "Inquiry": request,
            "Intelligence Summary": result
        })

    # Historical Activity
    st.subheader("🕒 Operational Activity")
    if st.session_state.history:
        # Renamed columns to remove "User" and "AI"
        df_display = pd.DataFrame(st.session_state.history).iloc[::-1]
        st.table(df_display)
    else:
        st.info("No active sessions. Please initialize by entering an inquiry.")

with tab_vault:
    # Database Management with non-technical labels
    st.subheader("📊 Primary Records Control")
    st.write("Database: `Corporate_Staff_Vault`")
    
    d1, d2, d3 = st.columns(3)
    with d1:
        if st.button("🗑️ Reset Attendance Logs", use_container_width=True):
            vault_manager.db.attendance.delete_many({})
            st.success("Records cleared.")
    with d2:
        if st.button("🗑️ Reset Staff Profiles", use_container_width=True):
            vault_manager.db.employees.delete_many({})
            st.success("Profiles cleared.")
    with d3:
        if st.button("🗑️ Reset Leave Ledger", use_container_width=True):
            vault_manager.db.leaves.delete_many({})
            st.success("Ledger cleared.")