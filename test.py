import os
import streamlit as st


def addieren(zahl1, zahl2):
  return zahl1 + zahl2


def multiplizieren(zahl1, zahl2):
  return zahl1 * zahl2


def subtrahieren(zahl1, zahl2):
  return zahl1 - zahl2


def potenzieren(basis, exponent):
  try:
    return basis ** exponent
  except OverflowError:
    return float('inf')


def _show_image_if_exists(path: str, caption: str = None) -> None:
  if os.path.exists(path):
    st.image(path, caption=caption, use_column_width=True)
  else:
    st.warning(f"Bild nicht gefunden: {path}")


st.title("Funktionen")
st.header("Welcome")

# Drei Bilder nebeneinander (prüfen, ob vorhanden)
img_c1, img_c2, img_c3 = st.columns(3)
with img_c1:
  _show_image_if_exists("Audi.jpg", "Audi")
with img_c2:
  _show_image_if_exists("verdoppeln.jpg", "Verdoppeln")
with img_c3:
  _show_image_if_exists("temp.jpg", "Temperatur")


# Zahleneingabe in zwei Spalten
col1, col2 = st.columns(2)
with col1:
  n1 = st.number_input("Geben Sie den ersten Wert ein", min_value=1, max_value=100, value=1, step=1)
with col2:
  n2 = st.number_input("Geben Sie den zweiten Wert ein", min_value=0, max_value=10, value=1, step=1)


# Auswahl der Funktion (inkl. Potenzieren)
auswahl = st.selectbox("Wählen Sie eine Funktion", ["Addition", "Subtraktion", "Multiplikation", "Potenzieren"]) 

if st.button("Berechnen!!"):
  if auswahl == "Addition":
    wert = addieren(int(n1), int(n2))
  elif auswahl == "Subtraktion":
    wert = subtrahieren(int(n1), int(n2))
  elif auswahl == "Multiplikation":
    wert = multiplizieren(int(n1), int(n2))
  elif auswahl == "Potenzieren":
    wert = potenzieren(int(n1), int(n2))
  else:
    wert = None

  if wert is not None:
    st.success(f"Ergebnis: {wert}")
  else:
    st.warning("Keine Funktion ausgewählt.")