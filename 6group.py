import streamlit as st

st.set_page_config(page_title="Heritage of the Great Steppes", layout="wide")

st.title("📜 Heritage of the Great Steppes")
st.write("SWOT and PEST analysis of the Naimans, Kereits, Merkits, and Jalairs")

# =====================
# SWOT Data
# =====================
swot_data = {
    "Naimans": {
        "Strengths": [
            "Union of 8 tribes (Segiz Oghuz)",
            "Strong military in 12th century",
            "Blend of Turkic and Mongolic elements",
        ],
        "Weaknesses": [
            "Long domination under Uighurs",
            "Ethnic heterogeneity → internal strife",
        ],
        "Opportunities": [
            "Alliances with other tribes",
            "Influence from Khitan Liao Empire",
        ],
        "Threats": [
            "Pressure from rising Mongols",
            "Gradual loss of independence",
        ],
    },
    "Kereits": {
        "Strengths": [
            "Powerful khanate under Wang Khan",
            "Adopted Nestorian Christianity early",
            "Political alliances incl. Genghis Khan",
        ],
        "Weaknesses": ["Mixed ethnic identity", "Internal betrayals/conflicts"],
        "Opportunities": ["Cooperation with Chinese dynasties", "Religious diplomacy"],
        "Threats": ["Rivalry with Naimans & Mongols", "Dependence on khans’ charisma"],
    },
    "Merkits": {
        "Strengths": [
            "Strong union near Selenga & Orkhon",
            "Shamanism & eagle totem as unifying factor",
        ],
        "Weaknesses": ["Lack of centralization", "Lost independence quickly"],
        "Opportunities": [
            "Alliances with Tatars & Taichiuts",
            "Role in ethnogenesis of Siberian/Steppe peoples",
        ],
        "Threats": ["Conquests of Temüjin", "Absorption into Mongol Empire"],
    },
    "Jalairs": {
        "Strengths": [
            "Ancient tribe (Kazakh tradition)",
            "Rich legends & cultural heritage",
            "Adaptability to migration/exchange",
        ],
        "Weaknesses": ["Unclear origins (Turkic/Mongolic)", "Dependent on larger empires"],
        "Opportunities": ["Integration in Mongol Empire", "Preservation of traditions"],
        "Threats": ["Risk of assimilation", "Pressure from neighbors"],
    },
}

# =====================
# PEST Data
# =====================
pest_data = {
    "Political": [
        "Tribal power struggles",
        "Influence of Uighur Khaganate, Liao, Mongol Empire",
        "System of khanates & confederations",
    ],
    "Economic": [
        "Nomadic livestock economy",
        "Trade with China & Central Asia",
        "Limited steppe resources",
    ],
    "Social": [
        "Blend of Turkic & Mongolic groups",
        "Religions: shamanism, Nestorian Christianity, later Islam",
        "Clan-based organization",
    ],
    "Technological": [
        "Military innovations (cavalry, bows, tactics)",
        "Influence from neighbors (Chinese metallurgy, script)",
        "Reliance on oral traditions",
    ],
}

# =====================
# Helper: Card Renderer
# =====================
def colored_card(title, items, color):
    text = "<br>".join([f"• {i}" for i in items])
    st.markdown(
        f"""
        <div style="background-color:{color}; padding:15px; border-radius:12px; margin-bottom:10px;
        box-shadow: 2px 2px 6px rgba(0,0,0,0.2);">
        <h4 style="margin:0; color:black;">{title}</h4>
        <p style="margin:0; color:black;">{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# =====================
# Show SWOT
# =====================
for tribe, swot in swot_data.items():
    st.header(f"SWOT: {tribe}")
    col1, col2 = st.columns(2)
    with col1:
        colored_card("Strengths", swot["Strengths"], "#d1f7c4")   # green
        colored_card("Opportunities", swot["Opportunities"], "#cce5ff")  # blue
    with col2:
        colored_card("Weaknesses", swot["Weaknesses"], "#ffe5cc")  # orange
        colored_card("Threats", swot["Threats"], "#f8d7da")  # red

# =====================
# Show PEST
# =====================
st.header("🌍 PEST Analysis")
col_p, col_e, col_s, col_t = st.columns(4)
colors = ["#f2d7d5", "#d5f5e3", "#d6eaf8", "#f9e79f"]

for (factor, items), color, col in zip(pest_data.items(), colors, [col_p, col_e, col_s, col_t]):
    with col:
        colored_card(factor, items, color)
