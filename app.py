"""
StudyMind AI — Clean Rewrite
No subjects · Text-based AI · Dark professional theme
"""

import streamlit as st
import requests
import PyPDF2, json, re, hashlib, time, random
from io import BytesIO
from datetime import datetime

st.set_page_config(page_title="StudyMind AI", page_icon="🧠", layout="wide", initial_sidebar_state="expanded")

# ══════════════════════════════════════════════════════════
#  MASTER CSS
# ══════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:ital,wght@0,700;0,900;1,700;1,900&display=swap');

:root {
  --bg: #030712;
  --card: #0d1117;
  --card2: #161b22;
  --border: rgba(99,102,241,0.25);
  --purple: #6366f1;
  --purple2: #818cf8;
  --cyan: #06b6d4;
  --green: #10b981;
  --pink: #ec4899;
  --amber: #f59e0b;
  --red: #ef4444;
  --text: #f1f5f9;
  --sub: #64748b;
  --muted: #334155;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

.stApp {
  background: var(--bg) !important;
  font-family: 'Inter', sans-serif !important;
}

/* Grid BG */
.stApp::before {
  content: '';
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background-image:
    linear-gradient(rgba(99,102,241,0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(99,102,241,0.04) 1px, transparent 1px);
  background-size: 48px 48px;
  mask-image: radial-gradient(ellipse 80% 80% at 50% 0%, black 30%, transparent 100%);
}

/* Glow blobs */
.stApp::after {
  content: '';
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background:
    radial-gradient(ellipse 60% 40% at 20% 10%, rgba(99,102,241,0.12) 0%, transparent 60%),
    radial-gradient(ellipse 50% 35% at 80% 80%, rgba(6,182,212,0.08) 0%, transparent 60%),
    radial-gradient(ellipse 40% 30% at 60% 40%, rgba(236,72,153,0.05) 0%, transparent 60%);
}

.stApp > * { position: relative; z-index: 1; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #050810 0%, #0a0f1a 100%) !important;
  border-right: 1px solid rgba(99,102,241,0.2) !important;
}
[data-testid="stSidebar"] * { color: var(--text) !important; }
[data-testid="stSidebar"] .stButton > button {
  background: transparent !important;
  border: 1px solid transparent !important;
  color: var(--sub) !important;
  border-radius: 10px !important;
  text-align: left !important;
  font-size: 0.875rem !important;
  font-weight: 600 !important;
  padding: 10px 14px !important;
  transition: all 0.2s !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
  background: rgba(99,102,241,0.1) !important;
  border-color: rgba(99,102,241,0.3) !important;
  color: var(--purple2) !important;
}

/* ── Buttons ── */
.stButton > button {
  background: linear-gradient(135deg, #6366f1, #4f46e5) !important;
  color: #fff !important; border: none !important;
  border-radius: 10px !important;
  padding: 11px 22px !important;
  font-weight: 700 !important; font-size: 0.9rem !important;
  width: 100% !important;
  transition: all 0.2s ease !important;
  box-shadow: 0 4px 14px rgba(99,102,241,0.35) !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 24px rgba(99,102,241,0.55) !important;
}
.stDownloadButton > button {
  background: linear-gradient(135deg, #059669, #10b981) !important;
  box-shadow: 0 4px 14px rgba(16,185,129,0.3) !important;
}

/* ── Inputs ── */
.stTextInput input, .stTextArea textarea {
  background: #0d1117 !important; color: #f1f5f9 !important;
  border: 1px solid rgba(99,102,241,0.35) !important;
  border-radius: 10px !important;
  font-size: 0.9rem !important; font-weight: 500 !important;
  font-family: 'Inter', sans-serif !important;
  caret-color: #818cf8 !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
  border-color: #6366f1 !important;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.18) !important;
  background: #111827 !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder { color: #374151 !important; }
.stTextInput label, .stTextArea label, .stSelectbox label, .stSlider label {
  color: #94a3b8 !important; font-size: 0.78rem !important;
  font-weight: 600 !important; text-transform: uppercase !important;
  letter-spacing: 0.06em !important;
}

/* ── Radio ── */
div[role="radiogroup"] label {
  background: #0d1117 !important;
  border: 1px solid rgba(99,102,241,0.3) !important;
  border-radius: 10px !important; padding: 12px 18px !important;
  margin: 6px 0 !important; color: #e2e8f0 !important;
  font-size: 0.9rem !important; font-weight: 600 !important;
  cursor: pointer !important; transition: all 0.18s !important;
}
div[role="radiogroup"] label:hover {
  background: #161b22 !important; border-color: #6366f1 !important;
}
div[role="radiogroup"] label p { color: #e2e8f0 !important; font-weight: 600 !important; margin: 0 !important; }
div[role="radiogroup"] label:has(input:checked) {
  background: rgba(99,102,241,0.15) !important; border-color: #818cf8 !important;
}

/* ── Select ── */
.stSelectbox > div > div {
  background: #0d1117 !important; border: 1px solid rgba(99,102,241,0.35) !important;
  border-radius: 10px !important; color: #f1f5f9 !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
  background: #0d1117 !important; border-radius: 12px !important;
  padding: 5px !important; border: 1px solid rgba(99,102,241,0.2) !important; gap: 4px !important;
}
.stTabs [data-baseweb="tab"] {
  background: transparent !important; border-radius: 8px !important;
  color: #64748b !important; font-weight: 700 !important; font-size: 0.85rem !important;
}
.stTabs [aria-selected="true"] {
  background: linear-gradient(135deg, #6366f1, #4f46e5) !important;
  color: #fff !important; box-shadow: 0 2px 10px rgba(99,102,241,0.4) !important;
}

/* ── Progress ── */
.stProgress > div > div {
  background: linear-gradient(90deg, #6366f1, #06b6d4) !important;
  border-radius: 99px !important;
}
.stProgress > div { background: #1e293b !important; border-radius: 99px !important; height: 6px !important; }

/* ── Expander ── */
.streamlit-expanderHeader {
  background: #0d1117 !important; border: 1px solid rgba(99,102,241,0.25) !important;
  border-radius: 10px !important; padding: 12px 16px !important;
}
.streamlit-expanderHeader p, .streamlit-expanderHeader span { color: #e2e8f0 !important; font-weight: 700 !important; }
.streamlit-expanderContent {
  background: #0a0f1a !important; border: 1px solid rgba(99,102,241,0.2) !important;
  border-top: none !important; border-radius: 0 0 10px 10px !important; padding: 14px !important;
}

/* ── Alerts ── */
.stSuccess > div { background: rgba(16,185,129,0.1) !important; border: 1px solid rgba(16,185,129,0.4) !important; border-radius: 10px !important; color: #6ee7b7 !important; font-weight: 600 !important; }
.stError > div   { background: rgba(239,68,68,0.1)  !important; border: 1px solid rgba(239,68,68,0.4)  !important; border-radius: 10px !important; color: #fca5a5 !important; font-weight: 600 !important; }
.stWarning > div { background: rgba(245,158,11,0.1) !important; border: 1px solid rgba(245,158,11,0.4) !important; border-radius: 10px !important; color: #fcd34d !important; font-weight: 600 !important; }
.stInfo > div    { background: rgba(6,182,212,0.08)  !important; border: 1px solid rgba(6,182,212,0.35)  !important; border-radius: 10px !important; color: #67e8f9 !important; font-weight: 600 !important; }

/* ── Metrics ── */
[data-testid="stMetric"] {
  background: #0d1117 !important; border: 1px solid rgba(99,102,241,0.25) !important;
  border-radius: 14px !important; padding: 20px !important; transition: all 0.25s !important;
}
[data-testid="stMetric"]:hover { border-color: rgba(99,102,241,0.55) !important; transform: translateY(-3px); }
[data-testid="stMetricValue"] { color: #818cf8 !important; font-size: 1.8rem !important; font-weight: 800 !important; }
[data-testid="stMetricLabel"] { color: #64748b !important; font-weight: 600 !important; }

/* ── File uploader ── */
[data-testid="stFileUploader"] {
  background: #0d1117 !important; border: 1px dashed rgba(99,102,241,0.4) !important;
  border-radius: 12px !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-thumb { background: rgba(99,102,241,0.4); border-radius: 99px; }
footer, #MainMenu, header { visibility: hidden !important; }
hr { border-color: rgba(99,102,241,0.15) !important; }

p, span, div, label, li, h2, h3 { color: var(--text) !important; }

/* ════ CUSTOM COMPONENTS ════ */

/* ══ LOGIN PAGE ══ */

/* Full-page background */
.login-bg {
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background: #030714;
}
.login-glow-1 {
  position: fixed; top: -200px; left: -200px; width: 700px; height: 700px;
  border-radius: 50%; pointer-events: none; z-index: 0;
  background: radial-gradient(circle, rgba(109,40,217,0.28) 0%, transparent 65%);
  animation: glowDrift1 14s ease-in-out infinite;
}
.login-glow-2 {
  position: fixed; bottom: -180px; right: -100px; width: 600px; height: 600px;
  border-radius: 50%; pointer-events: none; z-index: 0;
  background: radial-gradient(circle, rgba(6,182,212,0.18) 0%, transparent 65%);
  animation: glowDrift2 18s ease-in-out infinite;
}
.login-grid {
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background-image:
    linear-gradient(rgba(109,40,217,0.05) 1px, transparent 1px),
    linear-gradient(90deg, rgba(109,40,217,0.05) 1px, transparent 1px);
  background-size: 55px 55px;
}
@keyframes glowDrift1 { 0%,100%{transform:translate(0,0)} 50%{transform:translate(80px,60px)} }
@keyframes glowDrift2 { 0%,100%{transform:translate(0,0)} 50%{transform:translate(-60px,-50px)} }

/* Floating particles */
.p-dot {
  position: fixed; border-radius: 50%; background: rgba(255,255,255,0.65);
  pointer-events: none; z-index: 0;
  animation: pFloat linear infinite;
}
@keyframes pFloat {
  0%   { transform: translateY(100vh); opacity: 0; }
  5%   { opacity: 0.8; }
  95%  { opacity: 0.4; }
  100% { transform: translateY(-5vh); opacity: 0; }
}

/* ── LEFT SIDE ── */
.lp-wrap {
  position: relative; z-index: 2;
  padding: 48px 40px 48px 56px;
  display: flex; flex-direction: column; justify-content: center;
  min-height: 100vh;
}

.neon-pill {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(109,40,217,0.15);
  border: 1px solid rgba(109,40,217,0.5);
  border-radius: 999px; padding: 7px 18px;
  width: fit-content; margin-bottom: 32px;
  animation: fadeIn 0.6s ease both;
}
.neon-dot {
  width: 7px; height: 7px; border-radius: 50%; background: #7c3aed;
  box-shadow: 0 0 8px #7c3aed, 0 0 18px rgba(124,58,237,0.8);
  animation: dotBlink 2s ease-in-out infinite;
}
.neon-text {
  font-size: 0.68rem; font-weight: 700; letter-spacing: 0.15em;
  text-transform: uppercase; color: #a78bfa !important;
}
@keyframes dotBlink { 0%,100%{opacity:1;} 50%{opacity:0.2;} }

.headline-1 {
  font-family: 'Syne', sans-serif;
  font-size: 4rem; font-weight: 800; line-height: 1.05;
  color: #ffffff !important; margin: 0; display: block;
  animation: fadeIn 0.6s ease 0.1s both;
}
.headline-2 {
  font-family: 'Syne', sans-serif;
  font-size: 4rem; font-weight: 800; line-height: 1.05; display: block;
  background: linear-gradient(90deg, #a78bfa 0%, #38bdf8 55%, #34d399 100%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  background-clip: text; margin-bottom: 24px;
  animation: fadeIn 0.6s ease 0.15s both;
}
.lp-desc {
  font-size: 0.95rem; line-height: 1.75; color: #64748b !important;
  max-width: 420px; margin-bottom: 36px;
  animation: fadeIn 0.6s ease 0.2s both;
}

/* 3x2 feature grid */
.feat-grid {
  display: grid; grid-template-columns: repeat(3, 1fr);
  gap: 10px; max-width: 420px; margin-bottom: 32px;
  animation: fadeIn 0.6s ease 0.3s both;
}
.feat-cell {
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 14px; padding: 16px 10px; text-align: center;
  transition: all 0.22s;
}
.feat-cell:hover {
  background: rgba(124,58,237,0.14);
  border-color: rgba(124,58,237,0.45);
  transform: translateY(-4px);
  box-shadow: 0 10px 28px rgba(124,58,237,0.2);
}
.fc-icon { font-size: 1.55rem; display: block; margin-bottom: 8px; }
.fc-name { font-size: 0.7rem; font-weight: 700; color: #94a3b8 !important; line-height: 1.35; }

/* Stats row */
.stat-row {
  display: flex; gap: 0; border: 1px solid rgba(255,255,255,0.07);
  border-radius: 14px; overflow: hidden; max-width: 420px;
  animation: fadeIn 0.6s ease 0.4s both;
}
.stat-box {
  flex: 1; padding: 16px 12px; text-align: center;
  border-right: 1px solid rgba(255,255,255,0.07);
  background: rgba(255,255,255,0.02); transition: background 0.2s;
}
.stat-box:last-child { border-right: none; }
.stat-box:hover { background: rgba(124,58,237,0.1); }
.stat-num {
  font-family: 'Syne', sans-serif; font-size: 1.55rem; font-weight: 800;
  background: linear-gradient(135deg, #a78bfa, #38bdf8);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
  line-height: 1;
}
.stat-lbl {
  font-size: 0.62rem; font-weight: 700; color: #334155 !important;
  text-transform: uppercase; letter-spacing: 0.1em; margin-top: 4px;
}

/* ── RIGHT SIDE ── */
.rp-wrap {
  position: relative; z-index: 2;
  display: flex; align-items: center; justify-content: center;
  min-height: 100vh; padding: 32px 40px 32px 20px;
}

/* Glass card */
.auth-card {
  width: 100%; max-width: 400px;
  background: rgba(8,8,24,0.85);
  border: 1px solid rgba(124,58,237,0.35);
  border-radius: 24px; padding: 38px 34px;
  backdrop-filter: blur(28px);
  box-shadow: 0 0 0 1px rgba(255,255,255,0.04) inset,
              0 20px 60px rgba(0,0,0,0.6),
              0 0 60px rgba(124,58,237,0.1);
  position: relative; overflow: hidden;
  animation: cardIn 0.7s cubic-bezier(0.34,1.56,0.64,1) both;
}
.auth-card::before {
  content: '';
  position: absolute; top: 0; left: 15%; right: 15%; height: 1px;
  background: linear-gradient(90deg, transparent, rgba(167,139,250,0.9), rgba(56,189,248,0.6), transparent);
  animation: topShimmer 4s ease-in-out infinite;
}
@keyframes topShimmer { 0%,100%{opacity:0.5} 50%{opacity:1} }
.auth-card::after {
  content: ''; position: absolute; top: -100px; right: -100px;
  width: 250px; height: 250px; border-radius: 50%; pointer-events: none;
  background: radial-gradient(circle, rgba(124,58,237,0.12) 0%, transparent 70%);
}

/* Brand row */
.brand-row {
  display: flex; align-items: center; gap: 12px; margin-bottom: 28px;
}
.brand-icon {
  width: 44px; height: 44px; border-radius: 13px; flex-shrink: 0;
  background: linear-gradient(135deg, #7c3aed, #0ea5e9);
  display: flex; align-items: center; justify-content: center;
  font-size: 1.35rem;
  box-shadow: 0 4px 18px rgba(124,58,237,0.55), 0 0 35px rgba(124,58,237,0.2);
  animation: iconPulse 3s ease-in-out infinite;
}
@keyframes iconPulse {
  0%,100%{box-shadow:0 4px 18px rgba(124,58,237,0.55),0 0 35px rgba(124,58,237,0.2)}
  50%{box-shadow:0 4px 28px rgba(124,58,237,0.85),0 0 55px rgba(124,58,237,0.4)}
}
.brand-name-lg { font-family:'Syne',sans-serif; font-size:1.15rem; font-weight:800; color:#f1f5f9 !important; }
.brand-sub-sm  { font-size:0.68rem; color:#475569 !important; margin-top:2px; }

/* Form title */
.form-title { font-family:'Syne',sans-serif; font-size:1.45rem; font-weight:800; color:#f8fafc !important; margin-bottom:3px; }
.form-subtitle { font-size:0.8rem; color:#475569 !important; margin-bottom:6px; }
.form-bar { height:2px; width:40px; border-radius:99px; background:linear-gradient(90deg,#7c3aed,#38bdf8); margin-bottom:22px; }

@keyframes fadeIn { from{opacity:0;transform:translateY(12px)} to{opacity:1;transform:translateY(0)} }
@keyframes cardIn { from{opacity:0;transform:scale(0.92) translateY(16px)} to{opacity:1;transform:scale(1) translateY(0)} }

/* ── SIDEBAR NAV ── */
.nav-active {
  background: rgba(99,102,241,0.15) !important;
  border: 1px solid rgba(99,102,241,0.4) !important;
  border-radius: 10px !important;
  padding: 10px 14px !important; margin: 2px 0 !important;
  color: #818cf8 !important; font-weight: 700 !important; font-size: 0.875rem !important;
  display: flex; align-items: center; justify-content: space-between;
}

/* ── Section header ── */
.sec-head { display: flex; align-items: center; gap: 14px; margin-bottom: 24px; animation: fadeUp 0.4s ease both; }
.sec-icon {
  width: 48px; height: 48px; border-radius: 12px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.6rem; flex-shrink: 0;
  background: rgba(99,102,241,0.15); border: 1px solid rgba(99,102,241,0.3);
}
.sec-title { font-family: 'Space Grotesk', sans-serif; font-size: 1.5rem; font-weight: 800; color: #e2e8f0 !important; }
.sec-sub { font-size: 0.82rem; color: #475569 !important; margin-top: 2px; font-weight: 500; }

/* ── Output box ── */
.out-box {
  background: #0a0f1a; border: 1px solid rgba(99,102,241,0.35);
  border-left: 3px solid #6366f1; border-radius: 12px;
  padding: 22px 26px; font-size: 0.9rem; line-height: 1.8;
  white-space: pre-wrap; color: #e2e8f0 !important; font-weight: 500;
  animation: fadeUp 0.4s ease both;
}

/* ── Dashboard feature cards ── */
.dash-card {
  background: #0d1117; border: 1px solid rgba(99,102,241,0.2);
  border-radius: 14px; padding: 22px 18px; text-align: center;
  transition: all 0.25s ease; animation: fadeUp 0.5s ease both; cursor: pointer;
}
.dash-card:hover {
  border-color: rgba(99,102,241,0.5); transform: translateY(-5px);
  box-shadow: 0 12px 32px rgba(99,102,241,0.15);
}
.dash-icon { font-size: 2.2rem; margin-bottom: 10px; display: block; }
.dash-title { font-weight: 700; color: #e2e8f0 !important; font-size: 0.9rem; margin-bottom: 5px; }
.dash-desc { font-size: 0.75rem; color: #475569 !important; line-height: 1.5; font-weight: 500; }

/* ── Quiz ── */
.qcard {
  background: #0d1117; border: 1px solid rgba(99,102,241,0.3);
  border-radius: 14px; padding: 20px 24px; margin-bottom: 8px;
  animation: fadeUp 0.4s ease both;
}
.qnum { font-size: 0.7rem; color: #6366f1 !important; font-weight: 700; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 8px; }
.qtext { font-size: 1rem; color: #f1f5f9 !important; font-weight: 700; line-height: 1.5; }

.ans-correct { background: rgba(16,185,129,0.12) !important; border: 1px solid #10b981 !important; border-radius: 10px !important; padding: 12px 16px !important; margin: 6px 0 !important; color: #6ee7b7 !important; font-weight: 700 !important; font-size: 0.9rem !important; }
.ans-wrong   { background: rgba(239,68,68,0.1) !important;  border: 1px solid #ef4444 !important; border-radius: 10px !important; padding: 12px 16px !important; margin: 6px 0 !important; color: #fca5a5 !important; font-weight: 700 !important; font-size: 0.9rem !important; }
.ans-plain   { background: #0d1117 !important;              border: 1px solid rgba(99,102,241,0.2) !important; border-radius: 10px !important; padding: 12px 16px !important; margin: 6px 0 !important; color: #64748b !important; font-weight: 600 !important; font-size: 0.9rem !important; }

/* ── Score ── */
.score-ring {
  text-align: center; padding: 40px;
  background: linear-gradient(135deg, rgba(99,102,241,0.1), rgba(6,182,212,0.05));
  border: 1px solid rgba(99,102,241,0.3); border-radius: 20px;
  margin-top: 24px; animation: popIn 0.5s cubic-bezier(0.34,1.56,0.64,1) both;
}
.score-num { font-family: 'Space Grotesk', sans-serif; font-size: 5rem; font-weight: 900; line-height: 1; }

/* ── Flashcard ── */
.fc-card {
  background: linear-gradient(135deg, rgba(99,102,241,0.12), rgba(6,182,212,0.06));
  border: 1px solid rgba(99,102,241,0.4); border-radius: 20px;
  padding: 44px 32px; text-align: center; min-height: 210px; margin: 14px 0;
  box-shadow: 0 0 40px rgba(99,102,241,0.08); animation: fcFlip 0.35s ease both;
}
.fc-q { font-size: 1.1rem; font-weight: 700; color: #f1f5f9 !important; line-height: 1.5; }
.fc-a { font-size: 0.95rem; color: #67e8f9 !important; margin-top: 18px; padding-top: 18px; border-top: 1px solid rgba(6,182,212,0.25); line-height: 1.6; font-weight: 600; }

/* ── Mind map ── */
.mm-center {
  background: linear-gradient(135deg, #6366f1, #4f46e5); color: #fff !important;
  border-radius: 99px; padding: 12px 28px; font-weight: 800; font-size: 1rem;
  display: inline-block; box-shadow: 0 0 30px rgba(99,102,241,0.5); margin: 6px;
}
.mm-leaf {
  background: #161b22; border: 1px solid rgba(99,102,241,0.3);
  color: #a5b4fc !important; border-radius: 8px; padding: 5px 12px;
  font-size: 0.78rem; display: inline-block; font-weight: 600; margin: 3px;
  transition: all 0.18s;
}
.mm-leaf:hover { border-color: #818cf8; color: #e0e7ff !important; background: #1e1b4b; }

/* ── Chat ── */
.cu {
  background: rgba(99,102,241,0.1); border: 1px solid rgba(99,102,241,0.3);
  border-radius: 14px 14px 4px 14px; padding: 14px 18px;
  margin: 8px 0 8px 48px; animation: fadeUp 0.3s ease both;
}
.ca {
  background: #0d1117; border: 1px solid rgba(6,182,212,0.2);
  border-radius: 14px 14px 14px 4px; padding: 14px 18px;
  margin: 8px 48px 8px 0; animation: fadeUp 0.3s ease both;
}
.cn { font-size: 0.68rem; font-weight: 800; letter-spacing: 0.08em; margin-bottom: 6px; text-transform: uppercase; }
.ct { color: #e2e8f0 !important; font-weight: 500; line-height: 1.7; white-space: pre-wrap; }

/* ── Animations ── */
@keyframes fadeUp { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
@keyframes popIn  { from { opacity: 0; transform: scale(0.88); } to { opacity: 1; transform: scale(1); } }
@keyframes fcFlip { from { opacity: 0; transform: rotateX(-10deg); } to { opacity: 1; transform: rotateX(0); } }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
#  DATA
# ══════════════════════════════════════════════════════════
def hash_pw(p): return hashlib.sha256(p.encode()).hexdigest()

# Store users in session_state so new accounts persist across reruns
if "users_db" not in st.session_state:
    st.session_state.users_db = {
        "demo": {
            "password": hash_pw("demo123"),
            "name": "Demo Student", "joined": "2025-01-01", "sessions": 12,
        }
    }

def get_db(): return st.session_state.users_db

def login_user(u, p):
    r = get_db().get(u.lower().strip())
    return r and r["password"] == hash_pw(p)

def register_user(u, p, name):
    u = u.lower().strip()
    if u in get_db(): return False, "Username already taken."
    if len(p) < 6:    return False, "Password must be at least 6 characters."
    get_db()[u] = {
        "password": hash_pw(p), "name": name,
        "joined": datetime.now().strftime("%Y-%m-%d"), "sessions": 0,
    }
    return True, "Account created! Sign in now."

# ══════════════════════════════════════════════════════════
#  SESSION STATE
# ══════════════════════════════════════════════════════════
DEFS = {
    "logged_in": False, "username": "", "chat_history": [],
    "quiz_data": [], "quiz_answers": {}, "quiz_submitted": False,
    "flashcards": [], "fc_index": 0, "fc_show_answer": False,
    "active_tab": "Dashboard",
    "reg_success": False,
    "auth_page": "signin",
}
for k, v in DEFS.items():
    if k not in st.session_state: st.session_state[k] = v

# ══════════════════════════════════════════════════════════
#  AI ENGINE
# ══════════════════════════════════════════════════════════
HF_URL   = "https://router.huggingface.co/v1/chat/completions"
HF_MODEL = "meta-llama/Llama-3.1-8B-Instruct"
MAX_OUT  = 500

def get_token():
    try:    tok = st.secrets.get("HF_TOKEN", "")
    except: tok = ""
    if not tok:
        st.error("⚠️ Add `HF_TOKEN` to `.streamlit/secrets.toml` — Get one FREE at https://huggingface.co/settings/tokens")
        st.stop()
    return tok

def ai(prompt: str, max_tok: int = MAX_OUT) -> str:
    headers = {"Authorization": f"Bearer {get_token()}", "Content-Type": "application/json"}
    payload = {
        "model": HF_MODEL,
        "messages": [
            {"role": "system", "content": "You are StudyMind AI, a helpful and concise study tutor."},
            {"role": "user",   "content": prompt[:2800]},
        ],
        "max_tokens": min(max_tok, MAX_OUT), "temperature": 0.7, "stream": False,
    }
    try:
        r = requests.post(HF_URL, headers=headers, json=payload, timeout=90)
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"].strip() or "No response — please try again."
        elif r.status_code == 503:
            st.info("⏳ Model loading… retrying in 20s")
            time.sleep(20)
            r = requests.post(HF_URL, headers=headers, json=payload, timeout=120)
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"].strip()
            return "Still loading. Please click again."
        elif r.status_code == 401:
            st.error("❌ Invalid HuggingFace token."); st.stop()
        elif r.status_code == 429:
            return "Rate limited — please wait 30 seconds and retry."
        else:
            return f"API Error {r.status_code}: {r.text[:200]}"
    except requests.Timeout: return "Request timed out — please try again."
    except Exception as e:   return f"Error: {str(e)[:150]}"

# ══════════════════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════════════════
def sec_head(icon, title, sub=""):
    st.markdown(f"""
    <div class="sec-head">
      <div class="sec-icon">{icon}</div>
      <div>
        <div class="sec-title">{title}</div>
        {f'<div class="sec-sub">{sub}</div>' if sub else ''}
      </div>
    </div>""", unsafe_allow_html=True)

def input_box(label="Paste your study material…"):
    src = st.radio("📥 Input source", ["✍️ Type / Paste", "📄 Upload PDF"], horizontal=True)
    if "Type" in src:
        return re.sub(r'\s+', ' ', st.text_area(label, height=150, placeholder="Type a topic or paste your notes here…")).strip()
    pdf = st.file_uploader("Upload PDF", type=["pdf"])
    if pdf:
        try:
            r = PyPDF2.PdfReader(BytesIO(pdf.read()))
            t = re.sub(r'\s+', ' ', "\n".join(p.extract_text() or "" for p in r.pages)).strip()
            if t: st.success(f"✅ Extracted {len(t):,} characters!"); return t
        except Exception as e: st.error(f"PDF error: {e}")
    return ""

# ══════════════════════════════════════════════════════════
#  LOGIN PAGE
# ══════════════════════════════════════════════════════════
def render_login():
    st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&display=swap" rel="stylesheet">
    <div class="login-bg"></div>
    <div class="login-glow-1"></div>
    <div class="login-glow-2"></div>
    <div class="login-grid"></div>
    <div class="p-dot" style="left:5%;width:2px;height:2px;animation-duration:11s;animation-delay:0s;"></div>
    <div class="p-dot" style="left:15%;width:3px;height:3px;animation-duration:9s;animation-delay:2s;"></div>
    <div class="p-dot" style="left:28%;width:2px;height:2px;animation-duration:13s;animation-delay:1s;"></div>
    <div class="p-dot" style="left:42%;width:2px;height:2px;animation-duration:8s;animation-delay:3s;"></div>
    <div class="p-dot" style="left:58%;width:3px;height:3px;animation-duration:12s;animation-delay:0.5s;"></div>
    <div class="p-dot" style="left:72%;width:2px;height:2px;animation-duration:10s;animation-delay:4s;"></div>
    <div class="p-dot" style="left:88%;width:2px;height:2px;animation-duration:14s;animation-delay:1.5s;"></div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1.1, 0.9], gap="small")

    # ── LEFT ──
    with left:
        st.markdown("""
        <div class="lp-wrap">
          <div class="neon-pill">
            <span class="neon-dot"></span>
            <span class="neon-text">AI-Powered · Free · For Every Student</span>
          </div>
          <span class="headline-1">Study smarter.</span>
          <span class="headline-2">Score higher.</span>
          <div class="lp-desc">
            Turn any topic, lecture, or textbook into instant explanations,
            AI-generated quizzes, flashcard decks, and visual mind maps.
            Your personal tutor — always on.
          </div>
          <div class="feat-grid">
            <div class="feat-cell"><span class="fc-icon">💡</span><div class="fc-name">Instant<br>Explain</div></div>
            <div class="feat-cell"><span class="fc-icon">🎯</span><div class="fc-name">Smart<br>Quizzes</div></div>
            <div class="feat-cell"><span class="fc-icon">🃏</span><div class="fc-name">Flash<br>Cards</div></div>
            <div class="feat-cell"><span class="fc-icon">🗺️</span><div class="fc-name">Mind<br>Maps</div></div>
            <div class="feat-cell"><span class="fc-icon">📝</span><div class="fc-name">Smart<br>Notes</div></div>
            <div class="feat-cell"><span class="fc-icon">🤖</span><div class="fc-name">AI<br>Tutor</div></div>
          </div>
          <div class="stat-row">
            <div class="stat-box"><div class="stat-num">6+</div><div class="stat-lbl">AI Tools</div></div>
            <div class="stat-box"><div class="stat-num">∞</div><div class="stat-lbl">Topics</div></div>
            <div class="stat-box"><div class="stat-num">24/7</div><div class="stat-lbl">Available</div></div>
            <div class="stat-box"><div class="stat-num">Free</div><div class="stat-lbl">Always</div></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # ── RIGHT ──
    with right:
        # Spacer to vertically center the form
        st.markdown("<div style='height:60px'></div>", unsafe_allow_html=True)

        # Brand header
        st.markdown("""
        <div style="
          background: rgba(8,8,24,0.85);
          border: 1px solid rgba(124,58,237,0.35);
          border-radius: 24px 24px 0 0;
          padding: 28px 32px 0 32px;
          backdrop-filter: blur(28px);
          position: relative; overflow: hidden;
          box-shadow: 0 0 0 1px rgba(255,255,255,0.04) inset, 0 -4px 0 rgba(124,58,237,0.3) inset;
          margin: 0 8px;
          z-index: 2;
        ">
          <div style="position:absolute;top:0;left:15%;right:15%;height:1px;
            background:linear-gradient(90deg,transparent,rgba(167,139,250,0.9),rgba(56,189,248,0.6),transparent);
            animation:topShimmer 4s ease-in-out infinite;"></div>
          <div style="position:absolute;top:-100px;right:-100px;width:250px;height:250px;border-radius:50%;
            background:radial-gradient(circle,rgba(124,58,237,0.12) 0%,transparent 70%);pointer-events:none;"></div>
          <div style="display:flex;align-items:center;gap:12px;margin-bottom:24px;position:relative;z-index:1;">
            <div style="width:44px;height:44px;border-radius:13px;flex-shrink:0;
              background:linear-gradient(135deg,#7c3aed,#0ea5e9);
              display:flex;align-items:center;justify-content:center;font-size:1.35rem;
              box-shadow:0 4px 18px rgba(124,58,237,0.55),0 0 35px rgba(124,58,237,0.2);
              animation:iconPulse 3s ease-in-out infinite;">🧠</div>
            <div>
              <div style="font-family:'Syne',sans-serif;font-size:1.15rem;font-weight:800;color:#f1f5f9;">StudyMind AI</div>
              <div style="font-size:0.68rem;color:#475569;margin-top:2px;">Your intelligent study companion</div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Main form container
        with st.container():
            st.markdown("""
            <style>
            div[data-testid="stVerticalBlock"]:has(> div > div[data-testid="stTabs"]) {
              background: rgba(8,8,24,0.85) !important;
              border: 1px solid rgba(124,58,237,0.35) !important;
              border-top: none !important;
              border-radius: 0 0 24px 24px !important;
              padding: 0 32px 28px 32px !important;
              backdrop-filter: blur(28px) !important;
              margin: 0 8px !important;
              box-shadow: 0 20px 60px rgba(0,0,0,0.6), 0 0 60px rgba(124,58,237,0.1) !important;
            }
            </style>
            """, unsafe_allow_html=True)

            page = st.session_state.get("auth_page", "signin")

        # ── SIGN IN FORM ──
        if page == "signin":
            st.markdown("""
            <div class="form-title">Welcome back</div>
            <div class="form-subtitle">Sign in to continue your session</div>
            <div class="form-bar"></div>
            """, unsafe_allow_html=True)

            if st.session_state.get("reg_success", False):
                st.success("✓ Account created! Sign in below.")
                st.session_state.reg_success = False

            uname = st.text_input("Username", placeholder="Enter your username", key="lu")
            passw = st.text_input("Password", type="password", placeholder="Enter your password", key="lp")
            st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
            login_msg = st.empty()

            if st.button("Sign In  →", key="btn_login"):
                if not uname or not passw:
                    login_msg.warning("Please fill in all fields.")
                elif login_user(uname, passw):
                    st.session_state.logged_in = True
                    st.session_state.username  = uname.lower().strip()
                    get_db()[uname.lower().strip()]["sessions"] = get_db()[uname.lower().strip()].get("sessions", 0) + 1
                    st.rerun()
                else:
                    login_msg.error("Invalid username or password.")

            st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
            st.markdown("""
            <div style="text-align:center;font-size:0.8rem;color:#475569;">
              Don't have an account?
            </div>
            """, unsafe_allow_html=True)
            if st.button("Create a free account →", key="goto_signup"):
                st.session_state.auth_page = "signup"
                st.rerun()

        # ── SIGN UP FORM ──
        else:
            st.markdown("""
            <div class="form-title">Join StudyMind</div>
            <div class="form-subtitle">Create your free account in seconds</div>
            <div class="form-bar"></div>
            """, unsafe_allow_html=True)

            rn = st.text_input("Full Name",        placeholder="Your full name",           key="rn")
            ru = st.text_input("Username",         placeholder="Choose a unique username",  key="ru")
            rp = st.text_input("Password",         type="password", placeholder="Minimum 6 characters",  key="rp")
            rc = st.text_input("Confirm Password", type="password", placeholder="Repeat your password",   key="rc")
            st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
            reg_msg = st.empty()

            if st.button("Create Account  →", key="btn_reg"):
                if not rn or not ru or not rp:
                    reg_msg.error("Please fill in all fields.")
                elif rp != rc:
                    reg_msg.error("Passwords do not match.")
                else:
                    ok, msg = register_user(ru, rp, rn)
                    if ok:
                        st.session_state.reg_success = True
                        st.session_state.auth_page   = "signin"
                        st.rerun()
                    else:
                        reg_msg.error(msg)

            st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
            st.markdown("""
            <div style="text-align:center;font-size:0.8rem;color:#475569;">
              Already have an account?
            </div>
            """, unsafe_allow_html=True)
            if st.button("← Back to Sign In", key="goto_signin"):
                st.session_state.auth_page = "signin"
                st.rerun()

def render_sidebar():
    user = get_db().get(st.session_state.username, {})
    with st.sidebar:
        st.markdown(f"""
        <div style="padding: 18px 4px 14px; text-align: center;">
          <div style="font-size: 2.2rem; margin-bottom: 6px;">🧠</div>
          <div style="font-family: 'Space Grotesk', sans-serif; font-weight: 800; font-size: 1rem;
               background: linear-gradient(135deg, #f1f5f9, #818cf8);
               -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
            StudyMind AI
          </div>
        </div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div style="background: rgba(99,102,241,0.08); border: 1px solid rgba(99,102,241,0.2);
             border-radius: 12px; padding: 12px 14px; margin-bottom: 16px;">
          <div style="font-size: 0.62rem; color: #6366f1; font-weight: 700;
               text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 3px;">Logged in as</div>
          <div style="font-weight: 700; color: #e2e8f0; font-size: 0.88rem;">👤 {user.get('name', 'Student')}</div>
          <div style="font-size: 0.72rem; color: #334155; margin-top: 2px; font-weight: 500;">
            {user.get('sessions', 0)} sessions · since {user.get('joined', '—')}
          </div>
        </div>""", unsafe_allow_html=True)

        nav = [
            ("🏠", "Dashboard"),
            ("💡", "Explain"),
            ("📝", "Notes"),
            ("🎯", "Quiz"),
            ("🃏", "Flashcards"),
            ("🗺️", "Mind Map"),
            ("🤖", "Ask AI"),
        ]

        for icon, label in nav:
            if st.session_state.active_tab == label:
                st.markdown(f"""
                <div class="nav-active">
                  <span>{icon} &nbsp; {label}</span>
                  <span style="color:#6366f1;font-size:0.75rem;">●</span>
                </div>""", unsafe_allow_html=True)
            else:
                if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
                    st.session_state.active_tab = label
                    st.rerun()

        st.divider()
        if st.button("🚪  Logout", use_container_width=True):
            for k in list(st.session_state.keys()): del st.session_state[k]
            st.rerun()
        st.markdown("<div style='margin-top:12px;font-size:0.65rem;color:#1e293b;text-align:center;'>StudyMind AI © 2025</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
#  DASHBOARD
# ══════════════════════════════════════════════════════════
def render_dashboard():
    user = get_db().get(st.session_state.username, {})
    name = user.get("name", "Student").split()[0]

    st.markdown(f"""
    <div style="background: linear-gradient(135deg, rgba(99,102,241,0.12), rgba(6,182,212,0.06));
         border: 1px solid rgba(99,102,241,0.25); border-radius: 18px;
         padding: 38px 44px; margin-bottom: 28px; position: relative; overflow: hidden;
         animation: fadeUp 0.6s ease both;">
      <div style="position: absolute; top: -60px; right: -60px; width: 200px; height: 200px;
           border-radius: 50%; background: radial-gradient(circle, rgba(99,102,241,0.1) 0%, transparent 70%);
           pointer-events: none;"></div>
      <div style="font-size: 0.72rem; color: #818cf8; font-weight: 700; text-transform: uppercase;
           letter-spacing: 0.1em; margin-bottom: 10px;">Welcome back</div>
      <div style="font-family: 'Space Grotesk', sans-serif; font-size: 2rem; font-weight: 800;
           color: #f1f5f9; margin-bottom: 8px;">Hey {name}! Ready to study? 🚀</div>
      <div style="color: #475569; font-size: 0.9rem; font-weight: 500; line-height: 1.6; max-width: 480px;">
        Paste any topic or notes below and let AI do the heavy lifting — explanations, quizzes, flashcards and more.
      </div>
    </div>""", unsafe_allow_html=True)

    tools = [
        ("💡", "Explain",     "Get clear explanations for any topic or text you paste"),
        ("📝", "Notes",       "Auto-generate structured, exam-ready study notes"),
        ("🎯", "Quiz",        "Create MCQ quizzes from your content and get scored"),
        ("🃏", "Flashcards",  "Build active recall flashcard decks instantly"),
        ("🗺️", "Mind Map",   "Visualise concepts with AI-generated mind maps"),
        ("🤖", "Ask AI",      "Chat directly with your AI tutor for any doubt"),
    ]
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(tools):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="dash-card" style="animation-delay:{i*0.08}s">
              <span class="dash-icon">{icon}</span>
              <div class="dash-title">{title}</div>
              <div class="dash-desc">{desc}</div>
            </div>""", unsafe_allow_html=True)
            if st.button(f"Open →", key=f"dash_{title}"):
                st.session_state.active_tab = title; st.rerun()

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    tips = [
        "🎯 Quiz yourself after every session — it boosts retention by up to 40%.",
        "🃏 Spaced repetition with flashcards is the most effective study technique.",
        "🗺️ Mind maps help you see connections between ideas and remember more.",
        "💡 Always try to explain a concept in your own words first — then check.",
    ]
    st.info(f"**Study tip:** {random.choice(tips)}")

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Sessions",  user.get("sessions", 0))
    c2.metric("Tools",     "6 Unlocked")
    c3.metric("AI Model",  "Llama 3.1")
    c4.metric("Cost",      "Free")

# ══════════════════════════════════════════════════════════
#  EXPLAIN
# ══════════════════════════════════════════════════════════
def render_explain():
    sec_head("💡", "Concept Explainer", "Paste any text or enter a topic — AI will explain it clearly")
    topic    = st.text_input("Topic (optional)", placeholder="e.g. Newton's Laws, Recursion, Photosynthesis…")
    raw_text = input_box("Or paste your notes / content to explain:")
    c1, c2   = st.columns(2)
    with c1: level = st.select_slider("Level", ["Beginner", "Intermediate", "Advanced"], value="Intermediate")
    with c2: style = st.selectbox("Style", ["Detailed", "Simple (ELI5)", "Bullet Points", "Story-based"])
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    if st.button("⚡ Generate Explanation"):
        content = (raw_text or topic).strip()
        if not content: st.warning("Please enter a topic or paste some content first."); return
        with st.spinner("Generating explanation…"):
            prompt = f"""You are a knowledgeable tutor. Explain the following at {level} level in {style} style.

Content: "{content[:1200]}"

Use this format:
📌 DEFINITION: (1 clear sentence)
🔢 KEY POINTS: (3–4 numbered points)
🌍 EXAMPLE: (1 real-world analogy or example)
⚡ TAKEAWAY: (1 sentence summary)"""
            result = ai(prompt, 500)
        st.success("✅ Done!")
        st.markdown(f"<div class='out-box'>{result}</div>", unsafe_allow_html=True)
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        st.download_button("⬇️ Download", result, file_name="explanation.txt")

# ══════════════════════════════════════════════════════════
#  NOTES
# ══════════════════════════════════════════════════════════
def render_notes():
    sec_head("📝", "Smart Notes Generator", "Paste content and get structured study notes instantly")
    raw_text = input_box("Paste your study material:")
    c1, c2   = st.columns(2)
    with c1: style = st.radio("Style", ["Bullet Points", "Cornell Method", "Summary"], horizontal=True)
    with c2: focus = st.text_input("Focus area (optional)", placeholder="e.g. definitions, formulas, dates…")
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    if st.button("📝 Generate Notes"):
        if not raw_text.strip(): st.warning("Please provide some content first."); return
        with st.spinner("Creating notes…"):
            prompt = f"""You are a professional note-taker. Create {style} study notes from the content below.
{f'Focus especially on: {focus}' if focus else ''}
Make the notes concise, exam-focused, and well-structured with clear headings.

Content: {raw_text[:1200]}"""
            result = ai(prompt, 500)
        st.success("✅ Notes ready!")
        st.markdown(f"<div class='out-box'>{result}</div>", unsafe_allow_html=True)
        st.download_button("⬇️ Download Notes", result, file_name="notes.txt")

# ══════════════════════════════════════════════════════════
#  QUIZ
# ══════════════════════════════════════════════════════════
def render_quiz():
    sec_head("🎯", "Quiz Generator", "Paste content or a topic — AI generates MCQs and scores you")

    if not st.session_state.quiz_data:
        raw_text   = input_box("Content to quiz on:")
        topic_hint = st.text_input("Topic (if no content above)", placeholder="e.g. World War II, Python loops, DNA replication…")
        c1, c2     = st.columns(2)
        with c1: num_q      = st.slider("Number of Questions", 3, 8, 4)
        with c2: difficulty = st.select_slider("Difficulty", ["Easy", "Medium", "Hard"], value="Medium")
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        if st.button("🎯 Generate Quiz"):
            if not raw_text.strip() and not topic_hint.strip():
                st.warning("Please enter a topic or paste some content."); return
            topic = raw_text[:500] if raw_text.strip() else topic_hint
            all_q = []
            prog  = st.progress(0, text="Generating questions…")
            for qi in range(num_q):
                prog.progress((qi + 1) / num_q, text=f"Generating question {qi+1} of {num_q}…")
                p = f"""Generate 1 {difficulty} multiple-choice question about: {topic[:400]}
Return ONLY this JSON (no markdown, no extra text):
{{"question":"...","options":["A) ...","B) ...","C) ...","D) ..."],"answer":"A","explanation":"..."}}"""
                raw = ai(p, 280)
                try:
                    cleaned = re.sub(r"```json|```", "", raw).strip()
                    m = re.search(r'\{[^{}]+\}', cleaned, re.DOTALL)
                    if m:
                        obj = json.loads(m.group())
                        if "question" in obj and "options" in obj:
                            all_q.append(obj)
                except: pass
            prog.empty()
            if all_q:
                st.session_state.quiz_data      = all_q
                st.session_state.quiz_answers   = {}
                st.session_state.quiz_submitted = False
                st.rerun()
            else:
                st.error("Couldn't generate quiz. Try a clearer topic.")
    else:
        quiz      = st.session_state.quiz_data
        submitted = st.session_state.quiz_submitted

        st.markdown(f"""
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:22px;
             background:#0d1117;border:1px solid rgba(99,102,241,0.3);border-radius:14px;padding:18px 22px;">
          <div style="font-size:2rem;">🎯</div>
          <div>
            <div style="font-weight:800;color:#e2e8f0;font-size:1.1rem;">{len(quiz)}-Question Quiz</div>
            <div style="font-size:0.8rem;color:#475569;font-weight:500;">
              {'Review your answers below ✅' if submitted else 'Select one answer per question, then submit.'}
            </div>
          </div>
        </div>""", unsafe_allow_html=True)

        for i, q in enumerate(quiz):
            st.markdown(f"""
            <div class="qcard">
              <div class="qnum">Question {i+1} of {len(quiz)}</div>
              <div class="qtext">❓ {q['question']}</div>
            </div>""", unsafe_allow_html=True)

            if not submitted:
                ch = st.radio("", q.get("options", []), key=f"q_{i}", index=None, label_visibility="collapsed")
                if ch: st.session_state.quiz_answers[i] = ch[0]
            else:
                correct  = q.get("answer", "A")
                user_ans = st.session_state.quiz_answers.get(i, "")
                for opt in q.get("options", []):
                    letter = opt[0] if opt else ""
                    if letter == correct:
                        st.markdown(f'<div class="ans-correct">✅ {opt}  ← Correct Answer</div>', unsafe_allow_html=True)
                    elif letter == user_ans and user_ans != correct:
                        st.markdown(f'<div class="ans-wrong">❌ {opt}  ← Your Answer</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="ans-plain">○ {opt}</div>', unsafe_allow_html=True)
                if q.get("explanation"):
                    st.markdown(f"""
                    <div style="background:rgba(6,182,212,0.07);border:1px solid rgba(6,182,212,0.25);
                         border-radius:10px;padding:11px 16px;margin:8px 0 14px;color:#67e8f9;font-weight:600;font-size:0.85rem;">
                      💬 {q['explanation']}</div>""", unsafe_allow_html=True)
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            if not submitted and st.button("✅ Submit & See Score"):
                st.session_state.quiz_submitted = True; st.rerun()
        with c2:
            if st.button("🔄 New Quiz"):
                st.session_state.quiz_data=[]; st.session_state.quiz_answers={}
                st.session_state.quiz_submitted=False; st.rerun()

        if submitted:
            score = sum(1 for i, q in enumerate(quiz)
                        if st.session_state.quiz_answers.get(i) == q.get("answer", ""))
            total = len(quiz)
            pct   = int(score / total * 100)
            color = "#10b981" if pct >= 80 else "#f59e0b" if pct >= 50 else "#ef4444"
            emoji = "🏆 Outstanding!" if pct >= 90 else "🥇 Excellent!" if pct >= 80 else "👍 Good Job!" if pct >= 60 else "📚 Keep Studying!"
            grade = "A+" if pct >= 95 else "A" if pct >= 85 else "B" if pct >= 75 else "C" if pct >= 60 else "D" if pct >= 50 else "F"

            st.markdown(f"""
            <div class="score-ring">
              <div class="score-num" style="color:{color};">{pct}%</div>
              <div style="font-size:1.3rem;margin:8px 0;font-weight:800;color:#e2e8f0;">{emoji}</div>
              <div style="font-size:0.9rem;color:#64748b;margin-bottom:20px;">
                Grade: <span style="color:{color};font-weight:800;font-size:1.1rem;">{grade}</span>
              </div>
              <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
                <div style="background:rgba(16,185,129,0.12);border:1px solid #10b981;border-radius:12px;padding:14px 22px;min-width:80px;">
                  <div style="color:#10b981;font-weight:900;font-size:1.5rem;">{score}</div>
                  <div style="color:#6ee7b7;font-size:0.72rem;font-weight:700;">CORRECT</div>
                </div>
                <div style="background:rgba(239,68,68,0.1);border:1px solid #ef4444;border-radius:12px;padding:14px 22px;min-width:80px;">
                  <div style="color:#ef4444;font-weight:900;font-size:1.5rem;">{total-score}</div>
                  <div style="color:#fca5a5;font-size:0.72rem;font-weight:700;">WRONG</div>
                </div>
                <div style="background:rgba(99,102,241,0.12);border:1px solid #6366f1;border-radius:12px;padding:14px 22px;min-width:80px;">
                  <div style="color:#818cf8;font-weight:900;font-size:1.5rem;">{total}</div>
                  <div style="color:#c7d2fe;font-size:0.72rem;font-weight:700;">TOTAL</div>
                </div>
              </div>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
#  FLASHCARDS
# ══════════════════════════════════════════════════════════
def render_flashcards():
    sec_head("🃏", "Flashcard Deck", "Paste content — AI creates active recall flashcards")

    if not st.session_state.flashcards:
        raw_text = input_box("Content for flashcards:")
        num_fc   = st.slider("Number of Cards", 3, 10, 5)
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        if st.button("🃏 Generate Flashcards"):
            if not raw_text.strip(): st.warning("Please provide some content first."); return
            with st.spinner("Creating flashcards…"):
                prompt = f"""Create exactly {num_fc} flashcards from the content below.
Output ONLY a JSON array with no explanation, no markdown, no extra text.
Each object must have "question" and "answer" keys.
Example format:
[{{"question":"What is X?","answer":"X is Y."}},{{"question":"Define Z.","answer":"Z means W."}}]

Content: {raw_text[:1200]}"""
                raw = ai(prompt, 500)

                cards = []

                # Method 1: direct JSON array parse
                try:
                    cleaned = re.sub(r"```json|```", "", raw).strip()
                    m = re.search(r'\[.*\]', cleaned, re.DOTALL)
                    if m:
                        cards = json.loads(m.group())
                except: pass

                # Method 2: extract individual objects if array parse failed
                if not cards:
                    try:
                        objects = re.findall(r'\{[^{}]*"question"[^{}]*"answer"[^{}]*\}', raw, re.DOTALL)
                        for obj_str in objects:
                            try:
                                obj = json.loads(obj_str)
                                if "question" in obj and "answer" in obj:
                                    cards.append(obj)
                            except: pass
                    except: pass

                # Method 3: parse Q: A: pattern as fallback
                if not cards:
                    try:
                        qa_pairs = re.findall(r'[Qq][:\.\)]\s*(.+?)\s*[Aa][:\.\)]\s*(.+?)(?=\n[Qq]|$)', raw, re.DOTALL)
                        for q, a in qa_pairs:
                            cards.append({"question": q.strip(), "answer": a.strip()})
                    except: pass

                if cards:
                    st.session_state.flashcards     = cards
                    st.session_state.fc_index       = 0
                    st.session_state.fc_show_answer = False
                    st.rerun()
                else:
                    st.error("Could not parse flashcards. Please try again.")
                    with st.expander("Debug — raw AI output"):
                        st.code(raw[:600])
    else:
        cards = st.session_state.flashcards
        idx   = st.session_state.fc_index
        card  = cards[idx]
        st.progress((idx + 1) / len(cards))
        st.markdown(f'<div style="text-align:center;font-size:0.78rem;color:#475569;font-weight:600;margin-bottom:6px;">Card {idx+1} of {len(cards)}</div>', unsafe_allow_html=True)
        ans_html = f"<div class='fc-a'>💡 {card['answer']}</div>" if st.session_state.fc_show_answer else \
                   "<div style='color:#334155;font-weight:600;margin-top:14px;font-size:0.85rem;'>Click Reveal to see the answer</div>"
        st.markdown(f"<div class='fc-card'><div class='fc-q'>❓ {card['question']}</div>{ans_html}</div>", unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            if st.button("⬅️ Prev") and idx > 0:
                st.session_state.fc_index -= 1; st.session_state.fc_show_answer = False; st.rerun()
        with c2:
            if st.button("🙈 Hide" if st.session_state.fc_show_answer else "👁️ Reveal"):
                st.session_state.fc_show_answer = not st.session_state.fc_show_answer; st.rerun()
        with c3:
            if st.button("➡️ Next") and idx < len(cards) - 1:
                st.session_state.fc_index += 1; st.session_state.fc_show_answer = False; st.rerun()
        with c4:
            if st.button("🔄 Reset"):
                st.session_state.flashcards = []; st.rerun()

        with st.expander("📋 View All Cards"):
            for i, c in enumerate(cards):
                st.markdown(f"""
                <div style="background:#0d1117;border:1px solid rgba(99,102,241,0.25);border-radius:12px;padding:14px 18px;margin:6px 0;">
                  <div style="font-size:0.65rem;color:#6366f1;font-weight:700;margin-bottom:5px;">CARD {i+1}</div>
                  <div style="font-weight:700;color:#f1f5f9;margin-bottom:6px;">Q: {c['question']}</div>
                  <div style="color:#67e8f9;font-weight:600;font-size:0.88rem;">A: {c['answer']}</div>
                </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
#  MIND MAP
# ══════════════════════════════════════════════════════════
def render_mindmap():
    sec_head("🗺️", "Mind Map Generator", "Visualise any topic as a structured mind map")
    topic    = st.text_input("Topic", placeholder="e.g. Machine Learning, The French Revolution, Photosynthesis…")
    raw_text = input_box("Or paste notes to map:")
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    if st.button("🗺️ Generate Mind Map"):
        content = (topic or raw_text).strip()
        if not content: st.warning("Please enter a topic first."); return
        with st.spinner("Building mind map…"):
            prompt = f"""Create a detailed mind map for the topic: '{content}'.
Return ONLY valid JSON:
{{"center":"Topic","branches":[{{"name":"Branch 1","color":"#6366f1","children":["detail1","detail2","detail3"]}},{{"name":"Branch 2","color":"#06b6d4","children":["detail1","detail2"]}}]}}
Include exactly 4 branches with 2–3 children each. Use different colors."""
            raw = ai(prompt, 500)
        try:
            cleaned = re.sub(r"```json|```", "", raw).strip()
            m = re.search(r'\{.*\}', cleaned, re.DOTALL)
            if m: cleaned = m.group()
            mm = json.loads(cleaned)
            st.markdown(f"""<div style="text-align:center;margin:24px 0;">
              <span class="mm-center">{mm.get('center', 'Topic')}</span></div>""", unsafe_allow_html=True)
            branches = mm.get("branches", [])
            cols = st.columns(min(len(branches), 2) or 1)
            for i, b in enumerate(branches):
                with cols[i % len(cols)]:
                    bc = b.get("color", "#6366f1")
                    st.markdown(f"""
                    <div style="background:#0d1117;border:1px solid rgba(99,102,241,0.25);border-radius:14px;
                         padding:18px;margin-bottom:14px;text-align:center;">
                      <div style="background:rgba(99,102,241,0.1);border:1px solid {bc}55;
                           border-radius:99px;padding:7px 18px;font-weight:700;
                           color:{bc};font-size:0.85rem;display:inline-block;margin-bottom:10px;">
                        {b.get('name', 'Branch')}
                      </div>
                      <div style="display:flex;flex-wrap:wrap;gap:5px;justify-content:center;">
                        {''.join(f"<span class='mm-leaf'>{c}</span>" for c in b.get('children', []))}
                      </div>
                    </div>""", unsafe_allow_html=True)
            mm_txt = f"MIND MAP: {mm.get('center')}\n{'='*40}\n\n"
            for b in branches:
                mm_txt += f"▶ {b['name']}\n"
                for c in b.get("children", []): mm_txt += f"   • {c}\n"
                mm_txt += "\n"
            st.success("✅ Mind map generated!")
            st.download_button("⬇️ Download", mm_txt, file_name="mindmap.txt")
        except Exception as e:
            st.error(f"Parse error — please try again. ({e})")
            with st.expander("Raw output"): st.code(raw[:400])

# ══════════════════════════════════════════════════════════
#  ASK AI
# ══════════════════════════════════════════════════════════
def render_chat():
    sec_head("🤖", "Ask AI", "Chat with your AI tutor — clear any doubt instantly")

    if st.session_state.chat_history:
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.markdown(f"""<div class="cu">
                  <div class="cn" style="color:#818cf8;">👤 YOU</div>
                  <div class="ct">{msg['content']}</div></div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""<div class="ca">
                  <div class="cn" style="color:#67e8f9;">🤖 STUDYMIND AI</div>
                  <div class="ct">{msg['content']}</div></div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="background:#0d1117;border:1px solid rgba(99,102,241,0.2);border-radius:16px;
             padding:48px;text-align:center;margin-bottom:16px;">
          <div style="font-size:3rem;margin-bottom:12px;">🤖</div>
          <div style="font-size:1.1rem;color:#c7d2fe;font-weight:700;margin-bottom:6px;">Your AI Tutor is ready</div>
          <div style="color:#475569;font-size:0.88rem;font-weight:500;">Ask any question — concepts, formulas, problems, anything.</div>
        </div>""", unsafe_allow_html=True)

    st.divider()
    question = st.text_area("Your question", height=90,
        placeholder="e.g. Explain the difference between RAM and ROM / What is recursion? / How does photosynthesis work?")
    context  = st.text_area("Paste relevant notes (optional)", height=60,
        placeholder="Paste notes here for more context-aware answers…")

    c1, c2 = st.columns([4, 1])
    with c1:
        if st.button("🚀 Get Answer"):
            if not question.strip(): st.warning("Type your question first."); return
            st.session_state.chat_history.append({"role": "user", "content": question})
            with st.spinner("Thinking…"):
                ctx  = f"Relevant notes: {context[:300]}\n" if context.strip() else ""
                prev = ""
                if len(st.session_state.chat_history) > 1:
                    p = st.session_state.chat_history[-2:-1]
                    if p and p[0]["role"] == "user": prev = f"Previous question: {p[0]['content'][:100]}\n"
                prompt = f"""You are a helpful, knowledgeable study tutor.
{prev}{ctx}Student question: {question[:600]}

Give a clear, accurate, and helpful answer with an example where relevant."""
                answer = ai(prompt, 450)
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()
    with c2:
        if st.button("🗑️ Clear"):
            st.session_state.chat_history = []; st.rerun()

    if not st.session_state.chat_history:
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        st.markdown("**Try asking:**")
        suggestions = [
            "What is Newton's Third Law of Motion?",
            "Explain the difference between mitosis and meiosis",
            "What is Big O notation in algorithms?",
            "How does compound interest work?",
        ]
        cols = st.columns(2)
        for i, sug in enumerate(suggestions):
            with cols[i % 2]:
                if st.button(f"💬 {sug}", key=f"sug_{i}"):
                    st.session_state.chat_history.append({"role": "user", "content": sug})
                    with st.spinner("Thinking…"):
                        answer = ai(f"You are a helpful study tutor. Answer concisely with an example: {sug}", 400)
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    st.rerun()

# ══════════════════════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════════════════════
def render_main():
    render_sidebar()
    t = st.session_state.active_tab
    if   t == "Dashboard":  render_dashboard()
    elif t == "Explain":    render_explain()
    elif t == "Notes":      render_notes()
    elif t == "Quiz":       render_quiz()
    elif t == "Flashcards": render_flashcards()
    elif t == "Mind Map":   render_mindmap()
    elif t == "Ask AI":     render_chat()

if not st.session_state.logged_in:
    render_login()
else:
    render_main()