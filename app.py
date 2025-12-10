import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# --- 1. Konfigurasi Halaman ---
st.set_page_config(page_title="Regression Playground", layout="wide")

st.title("🎢 Linear vs Multiple Regression Playground")
st.markdown("""
Aplikasi ini mensimulasikan bagaimana **Machine Learning** memprediksi **Nilai Ujian** mahasiswa.
Coba pilih kombinasi fitur di sebelah kiri dan lihat perbedaannya!
""")

# --- 2. Membuat Data Dummy (Generative) ---
np.random.seed(42)
n_samples = 300

# Fitur-fitur
jam_belajar = np.random.normal(5, 2, n_samples)  # Rata-rata 5 jam
jam_tidur = np.random.normal(7, 1.5, n_samples) # Rata-rata 7 jam
main_game = np.random.normal(3, 2, n_samples)   # Rata-rata 3 jam
ukuran_sepatu = np.random.randint(36, 45, n_samples) # Random noise

# Rumus Asli (Ground Truth) + Noise
# Nilai = 40 + (5 * Belajar) + (2 * Tidur) - (3 * Game) + Error
nilai_ujian = 40 + (5 * jam_belajar) + (2 * jam_tidur) - (3 * main_game) + np.random.normal(0, 5, n_samples)

# Clip nilai biar logis (0-100)
nilai_ujian = np.clip(nilai_ujian, 0, 100)

# Masukkan ke DataFrame
df = pd.DataFrame({
    'Jam Belajar': jam_belajar,
    'Jam Tidur': jam_tidur,
    'Main Game (Jam)': main_game,
    'Ukuran Sepatu (Noise)': ukuran_sepatu,
    'Nilai Ujian': nilai_ujian
})

# --- 3. Sidebar Interaktif ---
st.sidebar.header("🔧 Konfigurasi Model")
st.sidebar.write("Pilih fitur yang mau dipakai:")

features = st.sidebar.multiselect(
    "Variabel Independent (X)",
    ['Jam Belajar', 'Jam Tidur', 'Main Game (Jam)', 'Ukuran Sepatu (Noise)'],
    default=['Jam Belajar'] # Default terpilih 1 biar jadi Simple Linear Regression
)

# --- 4. Logic Training Model ---
if len(features) > 0:
    X = df[features]
    y = df['Nilai Ujian']

    # Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train Model
    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # Evaluasi
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    # --- 5. Tampilan Utama ---
    
    # Kolom Metrik
    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Fitur", f"{len(features)} Fitur")
    col2.metric("Mean Absolute Error (MAE)", f"{mae:.2f}", help="Rata-rata kesalahan prediksi poin nilai.")
    col3.metric("R2 Score (Akurasi)", f"{r2:.2f}", help="Seberapa bagus model menjelaskan data (Maks 1.0).")

    st.markdown("---")

    # --- 6. Visualisasi Canggih ---
    
    # KASUS A: Simple Linear Regression (1 Fitur) -> Grafik 2D Garis
    if len(features) == 1:
        st.subheader(f"📉 Visualisasi Simple Linear Regression ({features[0]})")
        
        # Bikin garis regresi untuk plot
        x_range = np.linspace(X[features[0]].min(), X[features[0]].max(), 100).reshape(-1, 1)
        y_range_pred = model.predict(pd.DataFrame(x_range, columns=features))
        
        fig = px.scatter(df, x=features[0], y='Nilai Ujian', opacity=0.6, title="Data vs Garis Prediksi")
        fig.add_traces(go.Scatter(x=x_range.flatten(), y=y_range_pred, mode='lines', name='Regression Line', line=dict(color='red', width=3)))
        st.plotly_chart(fig, use_container_width=True)
        
        st.info("💡 **Insight:** Karena cuma 1 fitur, model menggambar **Garis Lurus** (2D).")

    # KASUS B: Multiple Linear Regression (2 Fitur) -> Grafik 3D Bidang
    elif len(features) == 2:
        st.subheader("🧊 Visualisasi Multiple Linear Regression (3D Plane)")
        
        # Setup Meshgrid untuk bidang 3D
        x1_range = np.linspace(df[features[0]].min(), df[features[0]].max(), 20)
        x2_range = np.linspace(df[features[1]].min(), df[features[1]].max(), 20)
        x1_mesh, x2_mesh = np.meshgrid(x1_range, x2_range)
        
        # Prediksi bidang datar
        mesh_data = pd.DataFrame({features[0]: x1_mesh.ravel(), features[1]: x2_mesh.ravel()})
        y_mesh = model.predict(mesh_data).reshape(x1_mesh.shape)

        fig = px.scatter_3d(df, x=features[0], y=features[1], z='Nilai Ujian', opacity=0.5, title="3D Scatter Plot")
        fig.add_traces(go.Surface(x=x1_range, y=x2_range, z=y_mesh, name='Regression Plane', opacity=0.8, colorscale='Viridis'))
        st.plotly_chart(fig, use_container_width=True)

        st.info("💡 **Insight:** Dengan 2 fitur, model menggambar **Bidang Datar (Plane)** di ruang 3D. Coba putar grafiknya!")

    # KASUS C: Multiple Linear Regression (>2 Fitur) -> Grafik Koefisien & Actual vs Pred
    else:
        st.subheader("📊 Analisis Multiple Linear Regression (Kompleks)")
        
        c1, c2 = st.columns(2)
        
        with c1:
            st.write("**Seberapa Penting Tiap Fitur? (Koefisien)**")
            coef_df = pd.DataFrame({'Fitur': features, 'Koefisien (Bobot)': model.coef_})
            fig_coef = px.bar(coef_df, x='Koefisien (Bobot)', y='Fitur', orientation='h', color='Koefisien (Bobot)', color_continuous_scale='RdBu')
            st.plotly_chart(fig_coef, use_container_width=True)
            st.caption("Bar ke kanan (Biru) = Nambah nilai. Bar ke kiri (Merah) = Mengurangi nilai.")
        
        with c2:
            st.write("**Kenyataan vs Prediksi**")
            compare_df = pd.DataFrame({'Actual': y_test, 'Predicted': y_pred})
            fig_comp = px.scatter(compare_df, x='Actual', y='Predicted', title="Actual vs Predicted")
            fig_comp.add_shape(type="line", line=dict(dash="dash", color="green"), x0=0, y0=0, x1=100, y1=100)
            st.plotly_chart(fig_comp, use_container_width=True)
            st.caption("Semakin nempel garis putus-putus, semakin jago modelnya.")

        st.info("💡 **Insight:** Karena fiturnya > 2, kita tidak bisa menggambar grafik 4D/5D. Kita analisis lewat bobot fitur dan akurasi.")

else:
    st.warning("👈 Silakan pilih minimal 1 fitur di sidebar sebelah kiri!")

# --- 7. Tampilkan Data ---
with st.expander("🔍 Intip Data Dummy"):
    st.dataframe(df.head(10))