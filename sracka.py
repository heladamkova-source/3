import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO

st.title("Body na kružnici")

# Vstupy od uživatele
x0 = st.number_input("Souřadnice středu X", value=0.0)
y0 = st.number_input("Souřadnice středu Y", value=0.0)
r = st.number_input("Poloměr kružnice", value=5.0)
n = st.number_input("Počet bodů", min_value=1, value=8)
barva = st.color_picker("Barva bodů", "#ff0000")

# Výpočet bodů
theta = np.linspace(0, 2*np.pi, int(n), endpoint=False)
x = x0 + r*np.cos(theta)
y = y0 + r*np.sin(theta)

# Vykreslení
fig, ax = plt.subplots()
ax.scatter(x, y, color=barva)
ax.set_aspect('equal', 'box')
ax.set_xlabel("x [m]")
ax.set_ylabel("y [m]")
ax.grid(True)

st.pyplot(fig)

# Download as PNG
buf = BytesIO()
fig.savefig(buf, format="png")
st.download_button(
    label="Stáhnout obrázek kružnice (PNG)",
    data=buf.getvalue(),
    file_name="kruznice.png",
    mime="image/png"
)

# Info o autorovi
if st.checkbox("Zobrazit informace o autorovi"):
    st.subheader("Informace o autorovi a projektu")
    st.write("""
    Tato webová aplikace byla vytvořena jako součást výuky informatiky.
    Jejím cílem je vizualizace bodů rozmístěných na kružnici podle uživatelských vstupů.

    **Autor:** Helena Adámková  
    **Univerzitní číslo (VUTID):** 277631  
    **Kontakt:** 277631@vutbr.cz 

    Použité technologie:  
    - Python  
    - Streamlit (pro tvorbu interaktivního webového rozhraní)  

    Projekt demonstruje práci s uživatelskými vstupy, tvorbu jednoduché grafické vizualizace
    a export výsledků. Zároveň slouží jako ukázka propojení programování s webovým rozhraním.
    """)