from __future__ import annotations
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st
from features import add_features
DATA_PATH = Path(__file__).resolve().parents[1] / "used_cars.csv"
MODEL_PATH = Path(__file__).resolve().parent / "model.pkl"
st.set_page_config(page_title="Ikinci El Arac Fiyat Tahmini", layout="wide")
st.title("Ikinci El Arac Fiyat Tahmini")
#st.caption("Arac bilgilerini girerek fiyat tahmini alabilirsiniz.")
if not MODEL_PATH.exists():
    st.warning("Model dosyasi bulunamadi. Once train_model.py calistirin.")
    st.stop()
model = joblib.load(MODEL_PATH)
raw_df = pd.read_csv(DATA_PATH)
raw_df["milage"] = (
    raw_df["milage"]
    .astype(str)
    .str.replace(" mi.", "", regex=False)
    .str.replace(",", "", regex=False)
)
raw_df["milage"] = pd.to_numeric(raw_df["milage"], errors="coerce")
raw_df["model_year"] = pd.to_numeric(raw_df["model_year"], errors="coerce")
min_year = int(raw_df["model_year"].min()) if raw_df["model_year"].notna().any() else 1990
max_year = int(raw_df["model_year"].max()) if raw_df["model_year"].notna().any() else 2024
brands = sorted(raw_df["brand"].dropna().unique())
models = sorted(raw_df["model"].dropna().unique())
fuels = sorted(raw_df["fuel_type"].dropna().unique())
engines = sorted(raw_df["engine"].dropna().unique())
transmissions = sorted(raw_df["transmission"].dropna().unique())
ext_cols = sorted(raw_df["ext_col"].dropna().unique())
int_cols = sorted(raw_df["int_col"].dropna().unique())
accidents = sorted(raw_df["accident"].dropna().unique())
clean_titles = sorted(raw_df["clean_title"].dropna().unique())

default_values = {
    "brand": raw_df["brand"].mode().iloc[0] if raw_df["brand"].notna().any() else "Unknown",
    "model": raw_df["model"].mode().iloc[0] if raw_df["model"].notna().any() else "Unknown",
    "model_year": int(raw_df["model_year"].median()) if raw_df["model_year"].notna().any() else 2020,
    "milage": int(raw_df["milage"].median()) if raw_df["milage"].notna().any() else 50000,
    "fuel_type": raw_df["fuel_type"].mode().iloc[0] if raw_df["fuel_type"].notna().any() else "Unknown",
    "engine": raw_df["engine"].mode().iloc[0] if raw_df["engine"].notna().any() else "Unknown",
    "transmission": raw_df["transmission"].mode().iloc[0] if raw_df["transmission"].notna().any() else "Unknown",
    "ext_col": raw_df["ext_col"].mode().iloc[0] if raw_df["ext_col"].notna().any() else "Unknown",
    "int_col": raw_df["int_col"].mode().iloc[0] if raw_df["int_col"].notna().any() else "Unknown",
    "accident": raw_df["accident"].mode().iloc[0] if raw_df["accident"].notna().any() else "Unknown",
    "clean_title": raw_df["clean_title"].mode().iloc[0] if raw_df["clean_title"].notna().any() else "Unknown",
}

def safe_index(options: list[str], value: str) -> int:
    try:
        return options.index(value)
    except ValueError:
        return 0
left_col, right_col = st.columns([3, 2], gap="large")

if "prediction" not in st.session_state:
    st.session_state.prediction = None

with left_col:
    st.subheader("Arac Bilgileri")
    with st.form("predict_form"):
        quick_mode = st.checkbox("Hizli tahmin (sadece model + yil)")

        row1 = st.columns(3)
        with row1[0]:
            brand = st.selectbox(
                "Marka",
                brands,
                index=safe_index(brands, default_values["brand"]),
                disabled=quick_mode,
            )
        with row1[1]:
            model_name = st.selectbox(
                "Model",
                models,
                index=safe_index(models, default_values["model"]),
            )
        with row1[2]:
            model_year = st.number_input(
                "Model Yili",
                min_value=min_year,
                max_value=max_year,
                value=max_year,
            )

        row2 = st.columns(3)
        with row2[0]:
            milage = st.number_input(
                "Kilometre (mil)",
                min_value=0,
                value=default_values["milage"],
                step=1000,
                disabled=quick_mode,
            )
        with row2[1]:
            fuel_type = st.selectbox(
                "Yakit Turu",
                fuels,
                index=safe_index(fuels, default_values["fuel_type"]),
                disabled=quick_mode,
            )
        with row2[2]:
            engine = st.selectbox(
                "Motor",
                engines,
                index=safe_index(engines, default_values["engine"]),
                disabled=quick_mode,
            )

        row3 = st.columns(3)
        with row3[0]:
            transmission = st.selectbox(
                "Sanziman",
                transmissions,
                index=safe_index(transmissions, default_values["transmission"]),
                disabled=quick_mode,
            )
        with row3[1]:
            ext_col = st.selectbox(
                "Dis Renk",
                ext_cols,
                index=safe_index(ext_cols, default_values["ext_col"]),
                disabled=quick_mode,
            )
        with row3[2]:
            int_col = st.selectbox(
                "Ic Renk",
                int_cols,
                index=safe_index(int_cols, default_values["int_col"]),
                disabled=quick_mode,
            )

        row4 = st.columns(3)
        with row4[0]:
            accident = st.selectbox(
                "Kaza Durumu",
                accidents,
                index=safe_index(accidents, default_values["accident"]),
                disabled=quick_mode,
            )
        with row4[1]:
            clean_title = st.selectbox(
                "Temiz Ruhsat",
                clean_titles,
                index=safe_index(clean_titles, default_values["clean_title"]),
                disabled=quick_mode,
            )
        with row4[2]:
            st.write("")

        submitted = st.form_submit_button("Tahmin Et")

    if quick_mode:
        st.caption("Diger alanlar veri setindeki en yaygin degerlerle doldurulur.")

if submitted:
    input_df = pd.DataFrame(
        [
            {
                "brand": brand,
                "model": model_name,
                "model_year": model_year,
                "milage": milage,
                "fuel_type": fuel_type,
                "engine": engine,
                "transmission": transmission,
                "ext_col": ext_col,
                "int_col": int_col,
                "accident": accident,
                "clean_title": clean_title,
            }
        ]
    )
    st.session_state.prediction = model.predict(input_df)[0]

with right_col:
    st.subheader("Tahmin Sonucu")
    price_value = "--"
    if st.session_state.prediction is not None:
        price_value = f"${st.session_state.prediction:,.2f}"
    st.markdown(
        f"""
        <div style="background:#ffffff; border:1px solid #e6e6e6; border-radius:12px; padding:20px; box-shadow:0 4px 12px rgba(0,0,0,0.08);">
            <div style="font-size:13px; color:#6b7280;">Tahmini Fiyat</div>
            <div style="font-size:28px; font-weight:700; color:#111827; margin-top:6px;">{price_value}</div>
            <div style="font-size:12px; color:#9ca3af; margin-top:6px;">USD</div>
        </div>
        """,
        unsafe_allow_html=True,
    )