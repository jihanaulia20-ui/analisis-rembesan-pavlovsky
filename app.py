
import math
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import streamlit.components.v1 as components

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

.guide-card {
    background: white;
    border: 1px solid #E4EAF0;
    border-radius: 13px;
    padding: 19px;
    min-height: 145px;
    margin-bottom: 12px;
}

.guide-number {
    color: #247B7B;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.guide-title {
    color: #193B55;
    font-size: 15px;
    font-weight: 800;
    margin-top: 9px;
    margin-bottom: 7px;
}

.guide-description {
    color: #718396;
    font-size: 12px;
    line-height: 1.7;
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
# 4. USER GUIDE
# ==========================================

st.markdown(
    '<div class="section-heading">01. Panduan Penggunaan Aplikasi</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Panduan singkat untuk membantu pengguna mengoperasikan aplikasi.</div>',
    unsafe_allow_html=True
)

panduan = [
    (
        "01", "Akses Aplikasi",
        "Buka tautan web aplikasi Pavlovsky melalui browser pada perangkat Anda."
    ),
    (
        "02", "Masukkan Parameter",
        "Isi data geometri bendungan dan karakteristik tanah pada kolom input."
    ),
    (
        "03", "Atur Perhitungan",
        "Tentukan nilai awal h1, toleransi kesalahan, interval kenaikan, dan iterasi maksimum."
    ),
    (
        "04", "Jalankan Aplikasi",
        "Tekan tombol Mulai Perhitungan untuk memproses data yang telah dimasukkan."
    ),
    (
        "05", "Amati Hasil",
        "Periksa tabel iterasi, hasil perhitungan, dan grafik yang ditampilkan."
    ),
    (
        "06", "Unduh Data",
        "Tekan tombol Download Data Iterasi untuk menyimpan hasil dalam format CSV."
    )
]

for i in range(0, len(panduan), 2):
    col1, col2 = st.columns(2)

    for col, item in zip([col1, col2], panduan[i:i+2]):
        with col:
            st.html(f"""
            <div class="guide-card">
                <div class="guide-number">STEP {item[0]}</div>
                <div class="guide-title">{item[1]}</div>
                <div class="guide-description">{item[2]}</div>
            </div>
            """)

st.divider()


# ==========================================
# 5. INPUT PARAMETERS
# ==========================================

st.markdown(
    '<div class="section-heading">02. Input Parameter</div>',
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
# 6. CALCULATION PROCESS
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

            h1 = round(h1 + kenaikan, 10)
            iterasi += 1


        # ==================================
        # 7. ITERATION HISTORY
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-heading">03. Riwayat Iterasi</div>',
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
        # 8. RESULT SUMMARY
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-heading">04. Hasil Perhitungan</div>',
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
            # 9. CONVERGENCE GRAPH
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
            # 10. DOWNLOAD DATA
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
        # 11. DAM ILLUSTRATION
        # Only appears after Calculate is pressed
        # ==========================================

        st.divider()

        st.markdown(
            '<div class="section-heading">06. Ilustrasi Bendungan Tanah</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-caption">Visualisasi konseptual aliran air dan rembesan dari sisi hulu menuju hilir.</div>',
            unsafe_allow_html=True
        )

        dam_svg = """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
        body {
            margin: 0;
            padding: 10px;
            background: #ffffff;
            font-family: Arial, sans-serif;
        }
        .container {
            background: #ffffff;
            border: 1px solid #E4EAF0;
            border-radius: 16px;
            padding: 10px;
        }
        svg {
            display: block;
            width: 100%;
            height: auto;
        }
        </style>
        </head>
        <body>
        <div class="container">

        <svg viewBox="0 0 900 420"
             xmlns="http://www.w3.org/2000/svg">

        <defs>
            <linearGradient id="soil" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#E2C79D"/>
                <stop offset="100%" stop-color="#A77B4C"/>
            </linearGradient>

            <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#A5E5EC"/>
                <stop offset="100%" stop-color="#258AA5"/>
            </linearGradient>

            <clipPath id="damShape">
                <polygon points="300,330 430,105 570,105 700,330"/>
            </clipPath>
        </defs>

        <!-- Ground -->
        <rect x="0" y="330" width="900" height="55" fill="#DCE3E5"/>
        <path d="M0 330 H900" stroke="#AAB8BD" stroke-width="3"/>

        <!-- Reservoir -->
        <path d="M20 185 H383.8 L300 330 H20 Z"
              fill="url(#water)"/>

        <!-- Animated water surface -->
        <path d="M20 185 Q65 178 110 185 T200 185 T290 185 T380 185"
              fill="none"
              stroke="#E8FBFF"
              stroke-width="4">
            <animate attributeName="d"
                values="
                M20 185 Q65 178 110 185 T200 185 T290 185 T380 185;
                M20 185 Q65 192 110 185 T200 185 T290 185 T380 185;
                M20 185 Q65 178 110 185 T200 185 T290 185 T380 185
                "
                dur="3s"
                repeatCount="indefinite"/>
        </path>

        <!-- Dam body -->
        <polygon points="300,330 430,105 570,105 700,330"
                 fill="url(#soil)"
                 stroke="#8F6943"
                 stroke-width="4"/>

        <!-- Soil layers -->
        <g clip-path="url(#damShape)"
           fill="none"
           stroke="#946F49"
           stroke-width="2"
           opacity="0.45">
            <path d="M270 175 Q450 155 730 180"/>
            <path d="M260 220 Q450 200 740 225"/>
            <path d="M250 265 Q450 245 750 270"/>
            <path d="M240 305 Q450 285 760 310"/>
        </g>

        <!-- Seepage path -->
        <path d="M320 220
                 Q390 205 455 235
                 Q530 265 600 295
                 Q650 315 700 330"
              fill="none"
              stroke="#087F9B"
              stroke-width="5"
              stroke-dasharray="10 8"
              stroke-linecap="round"/>

        <!-- Animated seepage particles -->
        <g fill="#087F9B">

            <circle r="6">
                <animateMotion
                    path="M320 220 Q390 205 455 235 Q530 265 600 295 Q650 315 700 330"
                    dur="4s"
                    repeatCount="indefinite"/>
            </circle>

            <circle r="5">
                <animateMotion
                    path="M320 220 Q390 205 455 235 Q530 265 600 295 Q650 315 700 330"
                    dur="4s"
                    begin="1.3s"
                    repeatCount="indefinite"/>
            </circle>

            <circle r="5">
                <animateMotion
                    path="M320 220 Q390 205 455 235 Q530 265 600 295 Q650 315 700 330"
                    dur="4s"
                    begin="2.6s"
                    repeatCount="indefinite"/>
            </circle>

        </g>

        <!-- Labels -->
        <g font-family="Arial, sans-serif" fill="#28475B">

            <text x="70" y="145" font-size="19" font-weight="bold">
                HULU
            </text>

            <text x="70" y="162" font-size="13">
                Air waduk
            </text>

            <text x="500" y="80"
                  text-anchor="middle"
                  font-size="16"
                  font-weight="bold">
                BENDUNGAN TANAH
            </text>

            <text x="730" y="290" font-size="19" font-weight="bold">
                HILIR
            </text>

            <text x="730" y="310" font-size="13">
                Kaki bendungan
            </text>

            <text x="470" y="285"
                  text-anchor="middle"
                  fill="#087F9B"
                  font-size="13"
                  font-weight="bold">
                Arah rembesan
            </text>

        </g>

        </svg>
        </div>
        </body>
        </html>
        """

        components.html(
            dam_svg,
            height=440,
            scrolling=False
        )


# ==========================================
# 12. ABOUT THE APPLICATION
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
# 13. FOOTER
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
