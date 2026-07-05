import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Mappa Diritti Umani", page_icon="🌍", layout="wide")
st.title("🌍 Monitoraggio Globale Violazioni Diritti Umani")

# --- IL PONTE CON GOOGLE SHEETS ---
# Sostituisci la stringa qui sotto con l'ID che hai copiato dal tuo link!
ID_FOGLIO = "1s2R3GQ3aaXgretMycKPkVeiMyrgXDlzyjz6JlvhG3qo"

# Questa formula magica dice a Pandas di scaricare il foglio come CSV in tempo reale
url_foglio = f"https://docs.google.com/spreadsheets/d/{ID_FOGLIO}/export?format=csv"

# Carichiamo i dati
try:
    df = pd.DataFrame(pd.read_csv(url_foglio))
except Exception as e:
    st.error("Errore di connessione al Database. Verifica che il foglio sia condiviso con 'Chiunque abbia il link'.")
    st.stop()

st.subheader("📍 Mappa Globale in Tempo Reale")

# Disegniamo la mappa solo se ci sono dati
if not df.empty:
    fig = px.scatter_geo(
        df,
        lat="lat",
        lon="lon",
        size="vittime",       
        color="causa",        
        hover_name="paese",   
        projection="natural earth" 
    )

    fig.update_geos(
        showcoastlines=True, coastlinecolor="DarkBlue",
        showland=True, landcolor="#E5E5E5",
        showocean=True, oceancolor="#C6E2FF", 
        showcountries=True, countrycolor="Gray", 
        showframe=False
    )

    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    col1, col2 = st.columns(2)
    col1.metric("Totale Vittime Registrate", df['vittime'].sum())
    col2.metric("Eventi Rilevati", len(df))
else:
    st.warning("Il database è attualmente vuoto. In attesa di nuovi dati dal bot...")
