import streamlit as st
import pandas as pd

st.set_page_config(page_title="Heritage of the Great Steppes", layout="wide")

st.title("📜 Heritage of the Great Steppes")
st.write("SWOT and PEST analysis of the Naimans, Kereits, Merkits, and Jalairs")

# =====================
# SWOT Data
# =====================
swot_data = {
    "Naimans": {
        "Strengths": ["Union of 8 tribes (Segiz Oghuz)", 
                      "Strong military in 12th century", 
                      "Blend of Turkic and Mongolic elements"],
        "Weaknesses": ["Long domination under Uighurs", 
                       "Ethnic heterogeneity → internal strife"],
        "Opportunities": ["Alliances with other tribes", 
                          "Influence from Khitan Liao Empire"],
        "Threats": ["Pressure from rising Mongols", 
                    "Gradual loss of independence"]
    },
    "Kereits": {
        "Strengths": ["Powerful khanate under Wang Khan", 
                      "Adopted Nestorian Christianity early", 
                      "Political alliances incl. Genghis Khan"],
        "Weaknesses": ["Mixed ethnic identity", 
                       "Internal betrayals/conflicts"],
        "Opportunities": ["Cooperation with Chinese dynasties", 
                          "Religious diplomacy"],
        "Threats": ["Rivalry with Naimans & Mongols", 
                    "Dependence on khans’ charisma"]
    },
    "Merkits": {
        "Strengths": ["Strong union near Selenga & Orkhon", 
                      "Shamanism & eagle totem as unifying factor"],
        "Weaknesses": ["Lack of centralization", 
                       "Lost independence quickly"],
        "Opportunities": ["Alliances with Tatars & Taichiuts", 
                          "Role in ethnogenesis of Siberian/Steppe peoples"],
        "Threats": ["Conquests of Temüjin", 
                    "Absorption into Mongol Empire"]
    },
    "Jalairs": {
        "Strengths": ["Ancient tribe (Kazakh tradition)", 
                      "Rich legends & cultural heritage", 
                      "Adaptability to migration/exchange"],
        "Weaknesses": ["Unclear origins (Turkic/Mongolic)", 
                       "Dependent on larger empires"],
        "Opportunities": ["Integration in Mongol Empire", 
                          "Preservation of traditions within bigger states"],
        "Threats": ["Risk of assimilation", 
                    "Pressure from neighbors"]
    }
}

# Display SWOT for each tribe
for tribe, swot in swot_data.items():
    st.subheader(f"SWOT: {tribe}")
    df = pd.DataFrame(dict([(k, pd.Series(v)) for k,v in swot.items()]))
    st.dataframe(df, use_container_width=True)

# =====================
# PEST Analysis
# =====================
pest_data = {
    "Political": [
        "Tribal power struggles",
        "Influence of Uighur Khaganate, Liao, Mongol Empire",
        "System of khanates & confederations"
    ],
    "Economic": [
        "Nomadic livestock economy",
        "Trade with China & Central Asia",
        "Limited steppe resources"
    ],
    "Social": [
        "Blend of Turkic & Mongolic groups",
        "Religions: shamanism, Nestorian Christianity, later Islam",
        "Clan-based organization"
    ],
    "Technological": [
        "Military innovations (cavalry, bows, tactics)",
        "Influence from neighbors (Chinese metallurgy, script)",
        "Reliance on oral traditions"
    ]
}

st.header("🌍 PEST Analysis")
pest_df = pd.DataFrame(dict([(k, pd.Series(v)) for k,v in pest_data.items()]))
st.dataframe(pest_df, use_container_width=True)
