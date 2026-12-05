
import math
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Pavlovsky | Seepage Analysis",
    page_icon="💧",
    layout="wide"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background: #F3F6FA;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(115deg, #183B56 0%, #245B70 65%, #287F80 100%);
    padding: 35px 38px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 24px rgba(24,59,86,0.12);
}

.hero-label {
    color: #A9E6DC;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.hero h1 {
    color: white;
    font-size: 35px;
    font-weight: 800;
    margin: 0;
    letter-spacing: 1px;
}

.hero-subtitle {
    color: #E0EDF2;
    font-size: 16px;
    font-weight: 600;
    margin-top: 5px;
}

.hero-description {
    color: #D1E2E9;
    font-size: 13px;
    margin-top: 14px;
    line-height: 1.8;
}

.section-heading {
    color: #193B55;
    font-size: 20px;
    font-weight: 800;
    margin-top: 15px;
    margin-bottom: 5px;
}

.section-caption {
    color: #8292A2;
    font-size: 12px;
    margin-bottom: 18px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 17px;
    border: 1px solid #E4EAF0;
    box-shadow: 0 4px 15px rgba(30,60,80,0.035);
}

div[data-testid="stFormSubmitButton"] button {
    background: #247B7B;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 48px;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #195F64;
    color: white;
}

div[data-testid="stNumberInput"] input {
    border-radius: 9px;
}

.metric-card {
    background: white;
    border: 1px solid #E5EAF0;
    border-radius: 15px;
    padding: 19px;
    min-height: 118px;
    box-shadow: 0 3px 12px rgba(30,60,80,0.035);
}

.metric-label {
    color: #7C8D9E;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #193B55;
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-unit {
    color: #9AA8B5;
    font-size: 11px;
    margin-top: 3px;
}

.result-banner {
    background: linear-gradient(110deg, #193F59, #247B7B);
    padding: 25px 28px;
    border-radius: 16px;
    color: white;
    margin-top: 15px;
    margin-bottom: 20px;
}

.result-banner-label {
    color: #C5E8E3;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.result-banner-value {
    color: #83E5D3;
    font-size: 34px;
    font-weight: 800;
    margin-top: 7px;
}

.result-banner-description {
    color: #D6E8E9;
    font-size: 12px;
    margin-top: 5px;
}

.info-card {
    background: #E9F3F5;
    border-left: 4px solid #318B8A;
    padding: 15px 18px;
    border-radius: 8px;
    color: #31596A;
    font-size: 13px;
    line-height: 1.7;
    margin: 12px 0 18px 0;
}

.footer {
    text-align: center;
    color: #8797A6;
    font-size: 11px;
    padding: 25px 10px;
    border-top: 1px solid #E1E8EE;
    margin-top: 40px;
}

div[data-testid="stExpander"] {
    background: white;
    border: 1px solid #E4EAF0;
    border-radius: 12px;
}

.stDownloadButton button {
    background: #E8F2F3;
    color: #205E68;
    border: 1px solid #C9E0E1;
    border-radius: 9px;
    font-weight: 700;
}

.stDownloadButton button:hover {
    background: #D5E9E9;
    color: #194D56;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.html("""
<div class="hero">
    <div class="hero-label">
        CIVIL ENGINEERING • COMPUTATIONAL PROJECT
    </div>
    <h1>💧 PAVLOVSKY</h1>
    <div class="hero-subtitle">
        Soil Dam Seepage Analysis
    </div>
    <div class="hero-description">
        Aplikasi analisis rembesan bendungan tanah menggunakan
        Metode Pavlovsky dengan pendekatan Trial and Error.
        <br><br>
        Masukkan parameter bendungan dan tentukan pengaturan
        iterasi untuk memperoleh hasil perhitungan.
    </div>
</div>
""")


# ==========================================
# 4. INPUT PARAMETERS
# ==========================================

st.markdown(
    '<div class="section-heading">01. Input Parameter</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Masukkan data teknis bendungan dan pengaturan perhitungan.</div>',
    unsafe_allow_html=True
)

with st.form("calculation_form"):

    st.markdown("### 🏗️ Geometri Bendungan")

    c1, c2, c3 = st.columns(3)

    with c1:
        H = st.number_input(
            "Tinggi muka air hulu, H (m)",
            min_value=0.000001,
            value=32.0,
            step=0.5
        )

    with c2:
        Hd = st.number_input(
            "Tinggi bendungan, Hd (m)",
            min_value=0.000001,
            value=35.0,
            step=0.5
        )

    with c3:
        B = st.number_input(
            "Lebar puncak bendungan, B (m)",
            min_value=0.000001,
            value=7.0,
            step=0.5
        )

    c4, c5 = st.columns(2)

    with c4:
        cot_beta1 = st.number_input(
            "Kemiringan lereng hulu, cot β1",
            min_value=0.000001,
            value=2.5,
            step=0.1
        )

    with c5:
        cot_beta2 = st.number_input(
            "Kemiringan lereng hilir, cot β2",
            min_value=0.000001,
            value=2.5,
            step=0.1
        )

    st.divider()

    st.markdown("### 🌱 Karakteristik Tanah")

    k = st.number_input(
        "Koefisien permeabilitas, k (m/detik)",
        min_value=0.000000001,
        value=0.000004,
        format="%.9f"
    )

    st.divider()

    st.markdown("### ⚙️ Pengaturan Iterasi")

    c6, c7 = st.columns(2)

    with c6:
        h1_awal = st.number_input(
            "Nilai awal h1 (m)",
            min_value=0.000001,
            value=0.5,
            step=0.5
        )

        epsilon = st.number_input(
            "Toleransi kesalahan ε (m)",
            min_value=0.000001,
            value=0.02,
            format="%.4f"
        )

    with c7:
        interval_h1 = st.number_input(
            "Interval kenaikan h1 (m)",
            min_value=0.000001,
            value=0.1,
            step=0.1,
            format="%.4f"
        )

        iterasi_maks = st.number_input(
            "Iterasi maksimum",
            min_value=1,
            value=1000,
            step=100
        )

    st.html("""
    <div class="info-card">
        <b>Petunjuk pengaturan iterasi</b><br>
        Interval kenaikan h1 dapat ditentukan sendiri oleh pengguna.
        Semakin kecil interval, semakin rapat nilai h1 yang diperiksa.
        Jumlah iterasi yang diperlukan juga dapat bertambah.
    </div>
    """)

    calculate = st.form_submit_button(
        "🔍  MULAI PERHITUNGAN",
        use_container_width=True
    )


# ==========================================
# 5. CALCULATION PROCESS
# ==========================================

if calculate:

    if H > Hd:

        st.error(
            "Tinggi muka air hulu (H) tidak boleh melebihi "
            "tinggi bendungan (Hd)."
        )

    elif not (0 < h1_awal < Hd):

        st.error(
            "Nilai awal h1 harus memenuhi ketentuan 0 < h1 < Hd."
        )

    else:

        h1 = h1_awal
        kenaikan = interval_h1
        iterasi = 0

        solusi = False
        kesalahan_perhitungan = False

        hasil = []

        h2 = None
        q = None

        # ==================================
        # PAVLOVSKY TRIAL AND ERROR
        # ==================================

        while h1 < Hd and iterasi < iterasi_maks:

            try:

                h21 = (
                    (B / cot_beta2) + Hd
                    - math.sqrt(
                        ((B / cot_beta2) + Hd) ** 2 - h1 ** 2
                    )
                )

                h22 = (
                    (cot_beta2 / cot_beta1)
                    * (H - h1)
                    * math.log(Hd / (Hd - h1))
                )

                e = abs(h21 - h22)

            except (ValueError, ZeroDivisionError, OverflowError):

                st.error(
                    "Perhitungan tidak dapat dilakukan. "
                    "Periksa kembali parameter yang dimasukkan."
                )

                kesalahan_perhitungan = True
                break

            memenuhi = e <= epsilon

            hasil.append({
                "Iterasi": iterasi + 1,
                "h1 (m)": h1,
                "h21 (m)": h21,
                "h22 (m)": h22,
                "e (m)": e,
                "Keterangan": (
                    "Memenuhi toleransi"
                    if memenuhi else "Belum memenuhi"
                )
            })

            if memenuhi:

                h2 = (h21 + h22) / 2
                q = (k * h2) / cot_beta2

                solusi = True
                break

            # Kenaikan h1 sesuai pilihan pengguna
            h1 = round(h1 + kenaikan, 10)

            iterasi += 1


        # ==================================
        # 6. ITERATION HISTORY
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-heading">02. Riwayat Iterasi</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-caption">Rekaman proses pencarian solusi menggunakan metode Trial and Error.</div>',
            unsafe_allow_html=True
        )

        if hasil:

            df = pd.DataFrame(hasil)

            st.dataframe(
                df.style.format({
                    "h1 (m)": "{:.4f}",
                    "h21 (m)": "{:.4f}",
                    "h22 (m)": "{:.4f}",
                    "e (m)": "{:.6f}"
                }),
                use_container_width=True,
                hide_index=True,
                height=420
            )

            col_a, col_b = st.columns(2)

            with col_a:
                st.caption(f"Jumlah iterasi: {len(hasil)}")

            with col_b:
                st.caption(
                    f"Interval yang digunakan: {interval_h1:g} m"
                )


        # ==================================
        # 7. RESULT SUMMARY
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-heading">03. Hasil Perhitungan</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-caption">Ringkasan hasil analisis rembesan bendungan tanah.</div>',
            unsafe_allow_html=True
        )

        if solusi:

            st.success(
                "Solusi ditemukan. Selisih kesalahan telah memenuhi toleransi."
            )

            def metric_card(label, value, unit):
                st.html(f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                    <div class="metric-unit">{unit}</div>
                </div>
                """)

            a, b, c = st.columns(3)

            with a:
                metric_card("Kedalaman h1", f"{h1:.4f}", "meter")

            with b:
                metric_card("Kedalaman h21", f"{h21:.4f}", "meter")

            with c:
                metric_card("Kedalaman h22", f"{h22:.4f}", "meter")

            st.write("")

            a, b, c = st.columns(3)

            with a:
                metric_card("Kedalaman h2", f"{h2:.4f}", "meter")

            with b:
                metric_card(
                    "Selisih kesalahan",
                    f"{e:.6f}",
                    "meter"
                )

            with c:
                metric_card(
                    "Jumlah iterasi",
                    str(len(hasil)),
                    "iterasi"
                )

            st.html(f"""
            <div class="result-banner">
                <div class="result-banner-label">
                    FINAL SEEPAGE DISCHARGE
                </div>
                <div class="result-banner-value">
                    {q:.4e}
                </div>
                <div class="result-banner-description">
                    Debit rembesan q (m³/detik per meter lebar bendungan)
                </div>
            </div>
            """)

            # ==================================
            # 8. CONVERGENCE GRAPH
            # ==================================

            st.markdown("### 📈 Grafik Konvergensi")

            st.caption(
                "Perbandingan nilai h21 dan h22 terhadap perubahan h1."
            )

            grafik = go.Figure()

            grafik.add_trace(go.Scatter(
                x=df["h1 (m)"],
                y=df["h21 (m)"],
                mode="lines+markers",
                name="h21",
                line=dict(color="#247B7B", width=3),
                marker=dict(size=7)
            ))

            grafik.add_trace(go.Scatter(
                x=df["h1 (m)"],
                y=df["h22 (m)"],
                mode="lines+markers",
                name="h22",
                line=dict(color="#E5A34D", width=3),
                marker=dict(size=7)
            ))

            grafik.update_layout(
                template="plotly_white",
                height=420,
                xaxis_title="Nilai h1 (m)",
                yaxis_title="Kedalaman aliran (m)",
                hovermode="x unified",
                legend=dict(
                    orientation="h",
                    y=1.12
                ),
                margin=dict(
                    l=20,
                    r=20,
                    t=35,
                    b=20
                )
            )

            st.plotly_chart(
                grafik,
                use_container_width=True
            )

            # ==================================
            # 9. DOWNLOAD DATA
            # ==================================

            st.markdown("### 📥 Unduh Hasil")

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ DOWNLOAD DATA ITERASI (CSV)",
                data=csv,
                file_name="hasil_iterasi_pavlovsky.csv",
                mime="text/csv",
                use_container_width=True
            )

        elif not kesalahan_perhitungan:

            st.warning(
                "Solusi tidak ditemukan dalam proses iterasi."
            )

            if h1 >= Hd:
                st.write(
                    "Pencarian berhenti karena nilai h1 "
                    "telah mencapai atau melebihi Hd."
                )
            else:
                st.write(
                    "Jumlah iterasi maksimum telah tercapai "
                    "sebelum toleransi kesalahan terpenuhi."
                )


# ==========================================
# 10. ABOUT THE APPLICATION
# ==========================================

st.divider()

with st.expander("ℹ️ Tentang Aplikasi dan Metode Pavlovsky"):

    st.markdown("""
    ### Pavlovsky — Soil Dam Seepage Analysis

    Aplikasi ini dikembangkan untuk membantu analisis
    rembesan pada bendungan tanah menggunakan Metode Pavlovsky.

    **Metode perhitungan**

    Program menggunakan pendekatan Trial and Error dengan
    membandingkan nilai kedalaman aliran h21 dan h22.

    **Parameter yang dapat diatur pengguna**

    - Nilai awal h1
    - Interval kenaikan h1
    - Toleransi kesalahan
    - Jumlah iterasi maksimum

    **Kriteria penghentian**

    Proses iterasi dihentikan apabila selisih absolut
    antara h21 dan h22 telah memenuhi toleransi kesalahan
    yang ditentukan pengguna.

    **Perhitungan debit**

    Debit rembesan dihitung menggunakan nilai h2,
    koefisien permeabilitas tanah, dan kemiringan lereng hilir.
    """)


# ==========================================
# 11. FOOTER
# ==========================================

st.html("""
<div class="footer">
    <b>PAVLOVSKY | SOIL DAM SEEPAGE ANALYSIS</b>
    <br>
    Civil Engineering Computational Application
    <br>
    Engineering • Numerical Computation • Soil Mechanics
</div>
""")
