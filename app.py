"""
PokéTeamBuilder - Streamlit Web UI
================================
A document/text analysis ML application that:
- Accepts natural language descriptions of a trainer's playstyle, team, or favorite Pokémon
- Uses TF-IDF + Cosine Similarity to match against Gen 1 Pokémon profiles
- Recommends an intelligent team of 6 with worded explanations
"""

import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from analyzer import analyze, TYPE_NAMES, _GEN1_TYPE_CHART
import io


def extract_text_from_file(uploaded_file):
    """Extract plain text from .txt, .pdf, or .docx uploaded files."""
    name = uploaded_file.name.lower()
    if name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8", errors="ignore")
    elif name.endswith(".pdf"):
        import pypdf
        reader = pypdf.PdfReader(io.BytesIO(uploaded_file.read()))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    elif name.endswith(".docx"):
        import docx
        doc = docx.Document(io.BytesIO(uploaded_file.read()))
        return "\n".join(p.text for p in doc.paragraphs)
    return ""

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PokéTeamBuilder",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Nunito:wght@400;600;700;800&display=swap');

/* Global */
html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 40%, #0f3460 100%);
    color: #f0f0f0;
}

/* Title */
.poke-title {
    font-family: 'Press Start 2P', monospace;
    font-size: 2rem;
    color: #FFD700;
    text-shadow: 3px 3px 0px #CC0000, 6px 6px 0px #000;
    text-align: center;
    padding: 1.5rem 0 0.5rem 0;
    letter-spacing: 2px;
}

.poke-subtitle {
    text-align: center;
    color: #aab4d4;
    font-size: 1rem;
    margin-bottom: 2rem;
    font-weight: 600;
}

/* Cards */
.pokemon-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
    border: 1px solid rgba(255, 215, 0, 0.3);
    border-radius: 16px;
    padding: 1.2rem;
    margin: 0.5rem 0;
    transition: transform 0.2s ease;
    backdrop-filter: blur(10px);
}

.pokemon-card:hover {
    transform: translateY(-3px);
    border-color: rgba(255, 215, 0, 0.7);
}

.slot-badge {
    background: #FFD700;
    color: #1a1a2e;
    font-family: 'Press Start 2P', monospace;
    font-size: 0.6rem;
    padding: 4px 8px;
    border-radius: 8px;
    display: inline-block;
    margin-bottom: 0.5rem;
}

.poke-name {
    font-size: 1.3rem;
    font-weight: 800;
    color: #FFD700;
    margin: 0.2rem 0;
}

.poke-score {
    font-size: 0.85rem;
    color: #aab4d4;
}

.score-fill {
    height: 6px;
    border-radius: 3px;
    background: linear-gradient(90deg, #FFD700, #FF6B35);
    margin: 0.4rem 0;
}

/* Type badges */
.type-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 700;
    margin: 2px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Info boxes */
.info-box {
    background: rgba(255, 215, 0, 0.08);
    border-left: 4px solid #FFD700;
    border-radius: 0 12px 12px 0;
    padding: 1rem 1.2rem;
    margin: 1rem 0;
    font-size: 0.95rem;
    line-height: 1.6;
}

.section-header {
    font-family: 'Press Start 2P', monospace;
    font-size: 0.75rem;
    color: #FFD700;
    margin: 2rem 0 1rem 0;
    letter-spacing: 1px;
}

/* Input area */
.stTextArea textarea {
    background: rgba(255,255,255,0.05) !important;
    color: #f0f0f0 !important;
    border: 1px solid rgba(255, 215, 0, 0.4) !important;
    border-radius: 12px !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 1rem !important;
}

.stTextArea textarea:focus {
    border-color: #FFD700 !important;
    box-shadow: 0 0 0 2px rgba(255,215,0,0.2) !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #FFD700, #FF6B35) !important;
    color: #1a1a2e !important;
    font-family: 'Press Start 2P', monospace !important;
    font-size: 0.65rem !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.8rem 2rem !important;
    letter-spacing: 1px !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(255, 215, 0, 0.4) !important;
}

/* Divider */
.gold-divider {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, #FFD700, transparent);
    margin: 2rem 0;
}

/* Tag chips */
.tag-chip {
    display: inline-block;
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    color: #ccd;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    margin: 3px;
}

.role-chip {
    display: inline-block;
    background: rgba(255, 215, 0, 0.15);
    border: 1px solid rgba(255, 215, 0, 0.4);
    color: #FFD700;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 700;
    margin: 3px;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: rgba(255,255,255,0.05); }
::-webkit-scrollbar-thumb { background: rgba(255,215,0,0.4); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ─── Type Color Map ────────────────────────────────────────────────────────────
TYPE_COLORS = {
    "Fire": "#FF6B35", "Water": "#4FC3F7", "Grass": "#66BB6A",
    "Electric": "#FFD700", "Psychic": "#F48FB1", "Ice": "#80DEEA",
    "Fighting": "#EF5350", "Ground": "#BCAAA4", "Rock": "#90A4AE",
    "Flying": "#CE93D8", "Bug": "#AED581", "Poison": "#BA68C8",
    "Normal": "#EEEEEE", "Ghost": "#7E57C2", "Dragon": "#5C6BC0",
}

def type_badge(t):
    color = TYPE_COLORS.get(t, "#888")
    return f'<span class="type-badge" style="background:{color}22; color:{color}; border:1px solid {color}55;">{t}</span>'

def score_bar(score, max_score=100):
    pct = min(score / max(max_score, 1) * 100, 100)
    return f'<div style="background:rgba(255,255,255,0.1);border-radius:3px;height:6px;"><div class="score-fill" style="width:{pct}%;"></div></div>'


# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="poke-title">⚡ PokéTeamBuilder</div>', unsafe_allow_html=True)
st.markdown('<div class="poke-subtitle">Gen 1–9 Team Recommender · Powered by TF-IDF & Cosine Similarity</div>', unsafe_allow_html=True)
st.markdown('<hr class="gold-divider">', unsafe_allow_html=True)

# ─── Input Section ────────────────────────────────────────────────────────────
col_input, col_hint = st.columns([2, 1])

with col_input:
    st.markdown('<div class="section-header">🎮 Describe Your Trainer</div>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload a document (.txt, .pdf, .docx)",
        type=["txt", "pdf", "docx"],
        label_visibility="visible"
    )

    prefill = ""
    if uploaded_file is not None:
        prefill = extract_text_from_file(uploaded_file)
        if prefill:
            st.success(f"Loaded {uploaded_file.name} — {len(prefill)} characters extracted.")
        else:
            st.warning("Could not extract text from the uploaded file.")

    user_input = st.text_area(
        label="Or type your description below",
        placeholder=(
            "Examples:\n"
            "• 'I love Gengar and want a fast offensive team that can put enemies to sleep'\n"
            "• 'I prefer bulky defensive tanks that can take hits and recover HP'\n"
            "• 'I want to build a team around Charizard with good type coverage'\n"
            "• 'I already have Starmie and Tauros, what should my other 4 be?'"
        ),
        value=prefill,
        height=160,
        label_visibility="visible"
    )

with col_hint:
    st.markdown('<div class="section-header">💡 Tips</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="color:#aab4d4; font-size:0.88rem; line-height:1.8;">
    You can describe:<br><br>
    🔴 A <b style="color:#FFD700">playstyle</b><br>
    <i>e.g. "aggressive fast attacker"</i><br><br>
    🔵 A <b style="color:#FFD700">Pokémon to build around</b><br>
    <i>e.g. "I want a team with Snorlax"</i><br><br>
    🟢 A <b style="color:#FFD700">current partial team</b><br>
    <i>e.g. "I have Alakazam and Lapras"</i><br><br>
    🟡 Any <b style="color:#FFD700">combination</b> of the above!
    </div>
    """, unsafe_allow_html=True)

analyze_btn = st.button("⚡ ANALYZE & BUILD TEAM")

# ─── Results ──────────────────────────────────────────────────────────────────
if analyze_btn:
    if not user_input.strip():
        st.warning("Please describe your playstyle or team first!")
    else:
        with st.spinner("Analyzing your trainer profile..."):
            result = analyze(user_input)

        st.markdown('<hr class="gold-divider">', unsafe_allow_html=True)

        # ── Analysis Summary ──
        st.markdown('<div class="section-header">🔍 Analysis Summary</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="info-box">{result["intro"]}</div>', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**Detected Playstyle**")
            roles_html = " ".join(f'<span class="role-chip">{r.title()}</span>' for r in result["detected_roles"])
            st.markdown(roles_html, unsafe_allow_html=True)
        with col2:
            st.markdown("**Key Concepts Detected**")
            kw_html = " ".join(f'<span class="tag-chip">{k}</span>' for k in result["key_concepts"])
            st.markdown(kw_html, unsafe_allow_html=True)
        with col3:
            if result["mentioned_pokemon"]:
                st.markdown("**Pokémon You Mentioned**")
                mon_html = " ".join(f'<span class="role-chip">{p}</span>' for p in result["mentioned_pokemon"])
                st.markdown(mon_html, unsafe_allow_html=True)
            elif result["detected_types"]:
                st.markdown("**Types You Mentioned**")
                t_html = " ".join(f'<span class="tag-chip">{t.title()}</span>' for t in result["detected_types"])
                st.markdown(t_html, unsafe_allow_html=True)

        st.markdown('<hr class="gold-divider">', unsafe_allow_html=True)

        # ── Recommended Team ──
        st.markdown('<div class="section-header">🏆 Your Recommended Team</div>', unsafe_allow_html=True)

        TYPE_CIRCLE_BG = {
            "Fire": "#F08030", "Water": "#6890F0", "Grass": "#78C850",
            "Electric": "#F8D030", "Psychic": "#F85888", "Ice": "#98D8D8",
            "Fighting": "#C03028", "Ground": "#E0C068", "Rock": "#B8A038",
            "Flying": "#A890F0", "Bug": "#A8B820", "Poison": "#A040A0",
            "Normal": "#A8A878", "Ghost": "#705898", "Dragon": "#7038F8",
        }

        team_items = ""
        for pokemon in result["team"]:
            primary_type = pokemon["types"][0]
            cc = TYPE_CIRCLE_BG.get(primary_type, "#888888")
            artwork = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{pokemon['id']}.png"
            types_html = "".join(type_badge(t) for t in pokemon["types"])
            team_items += f"""
            <div style="display:flex; flex-direction:column; align-items:center; gap:10px; min-width:0;">
              <div style="width:160px; height:160px; border-radius:50%; background:{cc};
                          position:relative; overflow:hidden; flex-shrink:0;
                          box-shadow:0 6px 24px rgba(0,0,0,0.45);">
                <div style="position:absolute;top:0;left:0;right:0;height:50%;background:rgba(255,255,255,0.18);"></div>
                <div style="position:absolute;left:0;right:0;height:10px;top:50%;transform:translateY(-50%);background:rgba(255,255,255,0.55);z-index:2;"></div>
                <div style="position:absolute;width:24px;height:24px;border-radius:50%;background:#fff;z-index:3;top:50%;left:50%;transform:translate(-50%,-50%);box-shadow:0 0 0 4px rgba(0,0,0,0.12);"></div>
                <img src="{artwork}" style="width:148px;height:148px;object-fit:contain;position:absolute;z-index:4;bottom:-6px;left:50%;transform:translateX(-50%);">
              </div>
              <div style="width:100%; background:{cc}28; border:1px solid {cc}66;
                          border-radius:14px; padding:10px 8px; text-align:center;">
                <div style="font-size:1rem; font-weight:800; color:#fff; margin-bottom:5px;">{pokemon['name']}</div>
                <div style="line-height:1.6;">{types_html}</div>
              </div>
            </div>
            """

        import json as _json
        max_score = max(p["score"] for p in result["team"]) if result["team"] else 1
        poke_data_js = _json.dumps([
            {
                "name": p["name"],
                "types": p["types"],
                "id": p["id"],
                "slot": p["slot"],
                "score": p["score"],
                "description": p["description"],
                "color": TYPE_CIRCLE_BG.get(p["types"][0], "#888"),
                "eff": p["effectiveness"],
                "maxScore": max_score,
                "gen": p.get("gen", 1),
            }
            for p in result["team"]
        ])

        team_grid_html = f"""<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ overflow: hidden; }}
  body {{ background: transparent; font-family: 'Nunito', sans-serif; color: #f0f0f0; }}
  #wrap {{ display: flex; flex-direction: column; gap: 14px; padding-bottom: 4px; }}
  #circles {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 14px; }}
  .poke-item {{ display: flex; flex-direction: column; align-items: center; gap: 8px; cursor: pointer; }}
  .circle {{
    width: 150px; height: 150px; border-radius: 50%;
    position: relative; overflow: hidden; flex-shrink: 0;
    box-shadow: 0 6px 20px rgba(0,0,0,0.45);
    transition: transform 0.15s, box-shadow 0.15s;
    border: 3px solid transparent;
  }}
  .poke-item:hover .circle {{
    transform: translateY(-4px);
    box-shadow: 0 10px 28px rgba(0,0,0,0.6);
    border-color: rgba(255,215,0,0.7);
  }}
  .circle-top {{ position:absolute;top:0;left:0;right:0;height:50%;background:rgba(255,255,255,0.18); }}
  .circle-stripe {{ position:absolute;left:0;right:0;height:9px;top:50%;transform:translateY(-50%);background:rgba(255,255,255,0.55);z-index:2; }}
  .circle-dot {{ position:absolute;width:22px;height:22px;border-radius:50%;background:#fff;z-index:3;top:50%;left:50%;transform:translate(-50%,-50%);box-shadow:0 0 0 4px rgba(0,0,0,0.12); }}
  .circle img {{ width:138px;height:138px;object-fit:contain;position:absolute;z-index:4;bottom:-4px;left:50%;transform:translateX(-50%); }}
  .name-card {{ width:100%;border-radius:12px;padding:8px 6px;text-align:center;border:1px solid rgba(255,255,255,0.15); }}
  .name-card .pname {{ font-size:0.88rem;font-weight:800;color:#fff;margin-bottom:4px; }}
  .type-badge {{ display:inline-block;padding:2px 8px;border-radius:20px;font-size:0.65rem;font-weight:700;margin:2px;text-transform:uppercase;letter-spacing:0.3px; }}
  /* Effectiveness panel */
  #eff-panel {{
    display: none;
    background: linear-gradient(145deg, #1a2744, #111d36);
    border: 1px solid rgba(255,215,0,0.35);
    border-radius: 16px; padding: 14px 16px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.6);
  }}
  #eff-panel.visible {{ display: block; }}
  .eff-header {{ display:flex;align-items:center;gap:10px;border-bottom:1px solid rgba(255,215,0,0.2);padding-bottom:10px;margin-bottom:10px; }}
  .eff-header img {{ width:48px;height:48px;object-fit:contain;image-rendering:pixelated; }}
  .eff-header .ename {{ font-size:1rem;font-weight:800;color:#FFD700; }}
  .eff-groups {{ display:flex;gap:14px;flex-wrap:wrap;margin-bottom:10px; }}
  .eff-group {{ flex:1;min-width:120px; }}
  .eff-group-label {{ font-size:0.68rem;font-weight:800;margin-bottom:4px; }}
  .eff-chip {{ display:inline-block;padding:2px 8px;border-radius:20px;font-size:0.7rem;font-weight:700;margin:2px;text-transform:capitalize; }}
  .eff-none {{ color:#445;font-size:0.75rem; }}
  .eff-grid {{ display:grid;grid-template-columns:repeat(5,1fr);gap:5px;border-top:1px solid rgba(255,215,0,0.15);padding-top:10px; }}
  .eff-cell {{ border-radius:7px;padding:5px 2px;text-align:center;font-size:0.6rem;font-weight:700; }}
  .eff-cell .etype {{ text-transform:capitalize;display:block; }}
  .eff-cell .emult {{ font-size:0.8rem;display:block;margin-top:1px; }}
  /* Slot cards */
  #slot-grid {{ display:grid;grid-template-columns:repeat(3,1fr);gap:14px; }}
  .slot-card {{
    background: linear-gradient(145deg,rgba(255,255,255,0.08),rgba(255,255,255,0.03));
    border: 1px solid rgba(255,215,0,0.3); border-radius:16px; padding:1rem;
  }}
  .slot-badge {{
    background:#FFD700;color:#1a1a2e;font-size:0.6rem;font-weight:800;
    padding:3px 8px;border-radius:8px;display:inline-block;margin-bottom:8px;
    font-family:monospace;letter-spacing:1px;
  }}
  .slot-inner {{ display:flex;align-items:center;gap:8px;margin-bottom:6px; }}
  .slot-inner img {{ width:56px;height:56px;image-rendering:pixelated; }}
  .poke-name {{ font-size:1.1rem;font-weight:800;color:#FFD700;margin-bottom:2px; }}
  .score-txt {{ font-size:0.82rem;color:#aab4d4;margin-bottom:4px; }}
  .score-bar-bg {{ height:6px;border-radius:3px;background:rgba(255,255,255,0.1);margin-bottom:8px; }}
  .score-bar-fill {{ height:6px;border-radius:3px;background:linear-gradient(90deg,#FFD700,#FF6B35); }}
  .slot-desc {{ color:#aab4d4;font-size:0.78rem;line-height:1.5; }}
</style>
</head>
<body>
<div id="wrap">
  <div id="circles"></div>
  <div id="eff-panel">
    <div class="eff-header">
      <img id="ep-sprite" src=""><div><div class="ename" id="ep-name"></div><div id="ep-types"></div></div>
    </div>
    <div class="eff-groups" id="ep-groups"></div>
    <div class="eff-grid" id="ep-grid"></div>
  </div>
  <div id="slot-grid"></div>
</div>

<script>
const TYPE_COLORS = {{
  Fire:"#F08030",Water:"#6890F0",Grass:"#78C850",Electric:"#F8D030",
  Psychic:"#F85888",Ice:"#98D8D8",Fighting:"#C03028",Ground:"#E0C068",
  Rock:"#B8A038",Flying:"#A890F0",Bug:"#A8B820",Poison:"#A040A0",
  Normal:"#A8A878",Ghost:"#705898",Dragon:"#7038F8"
}};
const EFF_STYLE = {{
  0:{{bg:"#2a1a4e",fg:"#CE93D8",label:"0×"}},
  0.25:{{bg:"#0a2540",fg:"#90CAF9",label:"¼×"}},
  0.5:{{bg:"#0d3a5c",fg:"#4FC3F7",label:"½×"}},
  1:{{bg:"#1e2a35",fg:"#445",label:"1×"}},
  2:{{bg:"#4a1010",fg:"#EF9090",label:"2×"}},
  4:{{bg:"#6b0f0f",fg:"#FFD700",label:"4×"}},
}};
const TYPE_ORDER = ["fire","water","grass","electric","psychic","ice","fighting","ground","rock","flying","bug","poison","normal","ghost","dragon"];
const TEAM = {poke_data_js};

function typeBadges(types) {{
  return types.map(t => {{
    const tc = TYPE_COLORS[t]||'#888';
    return `<span class="type-badge" style="background:${{tc}}22;color:${{tc}};border:1px solid ${{tc}}55;">${{t}}</span>`;
  }}).join('');
}}

// Build circles
const grid = document.getElementById('circles');
TEAM.forEach(p => {{
  const artwork = `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/${{p.id}}.png`;
  const item = document.createElement('div');
  item.className = 'poke-item';
  item.innerHTML = `
    <div class="circle" style="background:${{p.color}};">
      <div class="circle-top"></div><div class="circle-stripe"></div><div class="circle-dot"></div>
      <img src="${{artwork}}" alt="${{p.name}}">
    </div>
    <div class="name-card" style="background:${{p.color}}28;border-color:${{p.color}}55;">
      <div class="pname">${{p.name}}</div><div>${{typeBadges(p.types)}}</div>
    </div>`;
  item.addEventListener('mouseenter', () => showEff(p));
  grid.appendChild(item);
}});

grid.addEventListener('mouseleave', () => {{
  document.getElementById('eff-panel').classList.remove('visible');
  resizeFrame();
}});

function showEff(p) {{
  const panel = document.getElementById('eff-panel');
  const sprite = `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${{p.id}}.png`;
  document.getElementById('ep-sprite').src = sprite;
  document.getElementById('ep-name').textContent = p.name;
  document.getElementById('ep-types').innerHTML = typeBadges(p.types);
  const groups = [
    {{label:"💀 4× Weak",fg:"#FFD700",bg:"#6b0f0f",val:4}},
    {{label:"🔴 Weak (2×)",fg:"#EF9090",bg:"#4a1010",val:2}},
    {{label:"🔵 Resists (½×)",fg:"#4FC3F7",bg:"#0d3a5c",val:0.5}},
    {{label:"🔵 Resists (¼×)",fg:"#90CAF9",bg:"#0a2540",val:0.25}},
    {{label:"🚫 Immune (0×)",fg:"#CE93D8",bg:"#2a1a4e",val:0}},
  ];
  let groupsHtml = '';
  groups.forEach(g => {{
    const types = TYPE_ORDER.filter(t => p.eff[t] === g.val);
    if (!types.length) return;
    const chips = types.map(t => `<span class="eff-chip" style="background:${{g.bg}};color:${{g.fg}};">${{t}}</span>`).join('');
    groupsHtml += `<div class="eff-group"><div class="eff-group-label" style="color:${{g.fg}}">${{g.label}}</div>${{chips}}</div>`;
  }});
  document.getElementById('ep-groups').innerHTML = groupsHtml || '<span class="eff-none">No notable matchups</span>';
  let gridHtml = '';
  TYPE_ORDER.forEach(t => {{
    const val = p.eff[t]; const s = EFF_STYLE[val]||EFF_STYLE[1];
    gridHtml += `<div class="eff-cell" style="background:${{s.bg}};color:${{s.fg}};"><span class="etype">${{t}}</span><span class="emult">${{s.label}}</span></div>`;
  }});
  document.getElementById('ep-grid').innerHTML = gridHtml;
  panel.classList.add('visible');
  resizeFrame();
}}

// Build slot cards
const slotGrid = document.getElementById('slot-grid');
TEAM.forEach(p => {{
  const sprite = `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${{p.id}}.png`;
  const pct = Math.min(p.score / Math.max(p.maxScore, 1) * 100, 100).toFixed(1);
  const card = document.createElement('div');
  card.className = 'slot-card';
  card.innerHTML = `
    <div class="slot-badge">SLOT ${{p.slot}}</div>
    <div class="slot-inner">
      <img src="${{sprite}}" alt="${{p.name}}">
      <div><div class="poke-name">${{p.name}}</div><div>${{typeBadges(p.types)}}</div></div>
    </div>
    <div class="score-txt">Match Score: <b>${{p.score}}%</b> &nbsp;·&nbsp; <span style="color:#aab4d4;">Gen ${{p.gen}}</span></div>
    <div class="score-bar-bg"><div class="score-bar-fill" style="width:${{pct}}%"></div></div>
    <div class="slot-desc">${{p.description}}</div>`;
  slotGrid.appendChild(card);
}});

function resizeFrame() {{
  const h = document.getElementById('wrap').getBoundingClientRect().height + 8;
  window.parent.postMessage({{isStreamlitMessage: true, type: "streamlit:setFrameHeight", height: h}}, "*");
}}

// Initial resize after layout settles
setTimeout(resizeFrame, 100);
// Resize again once artwork images load
window.addEventListener('load', () => setTimeout(resizeFrame, 200));
</script>
</body></html>"""
        components.html(team_grid_html, height=700, scrolling=False)

        st.markdown('<hr class="gold-divider">', unsafe_allow_html=True)

        # ── Team Defence & Coverage ──
        st.markdown('<div class="section-header">🛡️ Team Defence & Coverage</div>', unsafe_allow_html=True)

        # Defence: for each attacking type, sum score per team member
        _def_score_map = {0: 2.0, 0.25: 1.5, 0.5: 1.0, 1: 0.0, 2: -1.0, 4: -2.0}
        defence_data = {}
        for atk_type in TYPE_NAMES:
            total = 0.0
            breakdown = []
            for p in result["team"]:
                mult = p["effectiveness"][atk_type]
                score = _def_score_map.get(mult, 0.0)
                total += score
                breakdown.append({"name": p["name"], "id": p["id"], "mult": mult})
            defence_data[atk_type] = {"total": round(total, 1), "breakdown": breakdown}

        # Coverage: for each defending type, count team members that hit super-effectively
        coverage_data = {}
        for def_type in TYPE_NAMES:
            count = 0
            breakdown = []
            for p in result["team"]:
                best_mult = max(
                    (_GEN1_TYPE_CHART.get(pt.lower(), {}).get(def_type.lower(), 1.0) for pt in p["types"]),
                    default=1.0
                )
                hits = best_mult >= 2
                if hits:
                    count += 1
                breakdown.append({"name": p["name"], "id": p["id"], "mult": best_mult, "hits": hits})
            coverage_data[def_type] = {"count": count, "breakdown": breakdown}

        defence_js = _json.dumps(defence_data)
        coverage_js = _json.dumps(coverage_data)

        team_analysis_html = f"""<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>
* {{ box-sizing:border-box; margin:0; padding:0; }}
body {{ background:transparent; font-family:'Nunito',sans-serif; color:#f0f0f0; padding:4px 0; }}
#container {{ display:flex; gap:14px; align-items:flex-start; }}
#info-panel {{
  width:196px; flex-shrink:0;
  background:linear-gradient(145deg,#1a2744,#111d36);
  border:1px solid rgba(255,215,0,0.25); border-radius:12px; padding:12px;
  min-height:120px;
}}
#info-title {{ font-size:0.72rem; font-weight:800; color:#aab4d4; margin-bottom:8px; text-transform:capitalize; }}
#info-items {{ font-size:0.72rem; }}
.info-row {{ display:flex; align-items:center; gap:6px; margin-bottom:5px; }}
.info-row img {{ width:30px; height:30px; image-rendering:pixelated; flex-shrink:0; }}
.info-mult {{ font-weight:800; font-size:0.75rem; min-width:44px; }}
.info-name {{ color:#dde; font-size:0.7rem; }}
.m-immune {{ color:#CE93D8; }}
.m-res {{ color:#4FC3F7; }}
.m-neutral {{ color:#778; }}
.m-weak {{ color:#EF9090; }}
.m-dblweak {{ color:#FFD700; }}
.m-se {{ color:#EF9090; }}
.m-none {{ color:#556; }}
#grids {{ flex:1; display:flex; flex-direction:column; gap:14px; }}
.grid-section {{ }}
.grid-title {{
  font-size:0.78rem; font-weight:800; color:#FFD700;
  text-align:center; margin-bottom:8px; letter-spacing:0.5px;
}}
.type-grid {{ display:grid; grid-template-columns:repeat(5,1fr); gap:6px; }}
.type-cell {{
  border-radius:8px; padding:7px 4px; text-align:center;
  cursor:pointer; transition:transform 0.12s, box-shadow 0.12s;
  border:2px solid transparent;
}}
.type-cell:hover {{ transform:scale(1.06); box-shadow:0 4px 14px rgba(0,0,0,0.5); }}
.type-cell.active {{ border-color:rgba(255,215,0,0.75) !important; transform:scale(1.06); }}
.tname {{ font-size:0.62rem; font-weight:800; display:block; text-transform:capitalize; }}
.tscore {{ font-size:0.82rem; font-weight:800; display:block; margin-top:3px; }}
.pos {{ color:#66BB6A; }}
.neg {{ color:#EF5350; }}
.zero {{ color:#778; }}
</style>
</head>
<body>
<div id="container">
  <div id="info-panel">
    <div id="info-title">Hover a type to see breakdown</div>
    <div id="info-items"></div>
  </div>
  <div id="grids">
    <div class="grid-section">
      <div class="grid-title">Team Defence</div>
      <div class="type-grid" id="def-grid"></div>
    </div>
    <div class="grid-section">
      <div class="grid-title">Team Type Coverage</div>
      <div class="type-grid" id="cov-grid"></div>
    </div>
  </div>
</div>
<script>
const TC = {{
  fire:"#F08030",water:"#6890F0",grass:"#78C850",electric:"#F8D030",
  psychic:"#F85888",ice:"#98D8D8",fighting:"#C03028",ground:"#E0C068",
  rock:"#B8A038",flying:"#A890F0",bug:"#A8B820",poison:"#A040A0",
  normal:"#A8A878",ghost:"#705898",dragon:"#7038F8"
}};
const TYPE_NAMES = ["fire","water","grass","electric","psychic","ice","fighting","ground","rock","flying","bug","poison","normal","ghost","dragon"];
const DEFENCE = {defence_js};
const COVERAGE = {coverage_js};

function multInfo(m) {{
  if (m === 0)    return {{cls:"m-immune", txt:"Immune"}};
  if (m <= 0.25)  return {{cls:"m-res",    txt:"¼×"}};
  if (m <= 0.5)   return {{cls:"m-res",    txt:"½×"}};
  if (m === 1)    return {{cls:"m-neutral", txt:"1×"}};
  if (m === 2)    return {{cls:"m-weak",   txt:"2×"}};
  return               {{cls:"m-dblweak", txt:"4×"}};
}}

let activeCell = null;
function showBreakdown(type, isDefence, cell) {{
  if (activeCell) activeCell.classList.remove('active');
  activeCell = cell;
  cell.classList.add('active');
  const tc = TC[type] || '#888';
  const title = document.getElementById('info-title');
  const items = document.getElementById('info-items');

  if (isDefence) {{
    const d = DEFENCE[type];
    title.innerHTML = `<span style="color:${{tc}}">${{type}}</span> attacks...`;
    items.innerHTML = d.breakdown.map(p => {{
      const mi = multInfo(p.mult);
      return `<div class="info-row">
        <img src="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${{p.id}}.png" alt="${{p.name}}">
        <span class="info-mult ${{mi.cls}}">${{mi.txt}}</span>
        <span class="info-name">${{p.name}}</span>
      </div>`;
    }}).join('');
  }} else {{
    const d = COVERAGE[type];
    title.innerHTML = `vs <span style="color:${{tc}}">${{type}}</span> types...`;
    items.innerHTML = d.breakdown.map(p => {{
      const se = p.hits;
      return `<div class="info-row">
        <img src="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${{p.id}}.png" alt="${{p.name}}">
        <span class="info-mult ${{se ? 'm-se' : 'm-none'}}">${{se ? '2×+ SE' : '—'}}</span>
        <span class="info-name">${{p.name}}</span>
      </div>`;
    }}).join('');
  }}
}}

function buildGrid(gridId, isDefence) {{
  const grid = document.getElementById(gridId);
  TYPE_NAMES.forEach(type => {{
    const d = isDefence ? DEFENCE[type] : COVERAGE[type];
    const val = isDefence ? d.total : d.count;
    const valStr = isDefence
      ? (val > 0 ? '+' + val : val === 0 ? '0' : '' + val)
      : (val > 0 ? '+' + val : '0');
    const cls = isDefence
      ? (val > 0 ? 'pos' : val < 0 ? 'neg' : 'zero')
      : (val > 0 ? 'pos' : 'zero');
    const tc = TC[type] || '#888';
    const cell = document.createElement('div');
    cell.className = 'type-cell';
    cell.style.cssText = `background:${{tc}}2a;border-color:${{tc}}55;`;
    cell.innerHTML = `<span class="tname" style="color:${{tc}}">${{type}}</span><span class="tscore ${{cls}}">${{valStr}}</span>`;
    cell.addEventListener('mouseenter', () => showBreakdown(type, isDefence, cell));
    grid.appendChild(cell);
  }});
}}

buildGrid('def-grid', true);
buildGrid('cov-grid', false);
</script>
</body></html>"""
        components.html(team_analysis_html, height=430, scrolling=False)

        st.markdown('<hr class="gold-divider">', unsafe_allow_html=True)

        # ── Summary & Interpretation ──
        st.markdown('<div class="section-header">📊 Team Analysis</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="info-box">{result["summary"]}</div>', unsafe_allow_html=True)

        # ── Charts ──
        col_chart1, col_chart2 = st.columns(2)

        with col_chart1:
            st.markdown("**Match Scores (Top 10 Pokémon)**")
            top10 = result["top_ranked"][:10]
            df_top = pd.DataFrame(top10)
            fig = px.bar(
                df_top, x="score", y="name", orientation="h",
                color="score",
                color_continuous_scale=["#1a1a2e", "#FFD700"],
                labels={"score": "Match Score (%)", "name": "Pokémon"},
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#f0f0f0",
                coloraxis_showscale=False,
                margin=dict(l=10, r=10, t=10, b=10),
                yaxis=dict(autorange="reversed"),
            )
            fig.update_traces(marker_line_width=0)
            st.plotly_chart(fig, use_container_width=True)

        with col_chart2:
            st.markdown("**Team Type Coverage**")
            type_counts = {}
            for p in result["team"]:
                for t in p["types"]:
                    type_counts[t] = type_counts.get(t, 0) + 1
            df_types = pd.DataFrame({"Type": list(type_counts.keys()), "Count": list(type_counts.values())})
            colors = [TYPE_COLORS.get(t, "#888") for t in df_types["Type"]]
            fig2 = px.pie(
                df_types, names="Type", values="Count",
                color_discrete_sequence=colors,
                hole=0.4,
            )
            fig2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                font_color="#f0f0f0",
                margin=dict(l=10, r=10, t=10, b=10),
                legend=dict(font=dict(color="#f0f0f0")),
                showlegend=True,
            )
            fig2.update_traces(textfont_color="#1a1a2e", textfont_size=12)
            st.plotly_chart(fig2, use_container_width=True)

        # ── How It Works ──
        with st.expander("⚙️ How PokéTeamBuilder Works (Academic Explanation)"):
            st.markdown("""
            ### Model: TF-IDF Vectorization + Cosine Similarity

            **Step 1 — Profile Corpus**  
            Each of the 1025 Gen 1–9 Pokémon has a rich text profile describing their role,
            playstyle, stats personality, type coverage, strengths, and weaknesses.
            These profiles serve as the "documents" in our corpus.

            **Step 2 — TF-IDF Vectorization**  
            The user's input and all Pokémon profiles are transformed into numerical vectors using 
            **TF-IDF (Term Frequency–Inverse Document Frequency)**. TF-IDF gives higher weight 
            to terms that are meaningful and distinctive (e.g., "offensive sweeper") while 
            downweighting common words. We use **bigrams** (1-2 word combinations) and 
            **sublinear TF scaling** for improved accuracy.

            **Step 3 — Cosine Similarity**  
            The user's TF-IDF vector is compared against each Pokémon's vector using 
            **Cosine Similarity**, which measures the angle between two vectors in high-dimensional 
            space. A score closer to 1.0 means the descriptions are highly aligned.

            **Step 4 — Team Building with Diversity**  
            Rather than just listing the top 6 highest-scoring Pokémon (which might all be the 
            same type), PokéAnalyzer applies a **type diversity filter** to ensure your team 
            has broad coverage. It greedily selects the highest-scoring Pokémon that introduces 
            new type coverage to the team.

            **Step 5 — Intelligent Output**  
            Detected playstyle roles (tank, sweeper, support, etc.) are used alongside the 
            similarity scores to generate **worded recommendations** that explain *why* each 
            Pokémon was selected — going beyond raw numbers to produce meaningful, interpretable outputs.
            """)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown('<hr class="gold-divider">', unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; color:#556; font-size:0.78rem; padding-bottom:1rem;">
    PokéTeamBuilder · Gen 1–9 Text Analysis ML Project · TF-IDF + Cosine Similarity<br>
    Pokémon and all related names are trademarks of Nintendo / Game Freak.
</div>
""", unsafe_allow_html=True)
