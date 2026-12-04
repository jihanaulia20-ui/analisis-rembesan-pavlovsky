
import math
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Pavlovsky | Seepage Analysis",
    page_icon="💧",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FA;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

.hero {
    background: linear-gradient(120deg, #10243A, #183E55);
    padding: 36px;
    border-radius: 18px;
    color: white;
    margin-bottom: 28px;
    border: 1px solid #284A60;
}

.hero h1 {
    font-size: 32px;
    font-weight: 800;
    color: white;
    margin-bottom: 8px;
}

.hero p {
    color: #C5D7E3;
    font-size: 14px;
}

.eyebrow {
    color: #53D6C1;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.section-title {
    color: #142C43;
    font-size: 21px;
    font-weight: 800;
    margin-top: 20px;
}

.metric-card {
    background: white;
    border: 1px solid #E2EAF0;
    border-radius: 14px;
    padding: 20px;
    min-height: 112px;
    box-shadow: 0 3px 12px rgba(20,44,67,0.04);
}

.metric-label {
    color: #738396;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #142C43;
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-unit {
    color: #8293A3;
    font-size: 11px;
}

.result-card {
    background: linear-gradient(120deg, #123B50, #176B70);
    border-radius: 16px;
    padding: 25px;
    color: white;
    margin-top: 15px;
}

.result-card h2 {
    color: white;
    font-size: 14px;
}

.result-card .value {
    font-size: 32px;
    font-weight: 800;
    color: #64E1CC;
}

.result-card p {
    color: #D3E9E9;
    font-size: 12px;
}

.footer {
    text-align: center;
    color: #8293A3;
    font-size: 11px;
    padding: 25px;
    border-top: 1px solid #E2EAF0;
    margin-top: 45px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #E2EAF0;
}

.stButton button, div[data-testid="stFormSubmitButton"] button {
    background: #176B70;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 700;
    min-height: 46px;
}

.stButton button:hover, div[data-testid="stFormSubmitButton"] button:hover {
    background: #124F55;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">CIVIL ENGINEERING • COMPUTATIONAL ANALYSIS</div>
    <h1>PAVLOVSKY</h1>
    <h3 style="color:#DCEAF2;font-weight:500;">
        SOIL DAM SEEPAGE ANALYSIS
    </h3>
    <p>
        Analisis rembesan bendungan tanah menggunakan
        Metode Pavlovsky dengan pendekatan Trial and Error.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# INPUT PARAMETERS
# ==========================================

st.markdown('<div class="section-title">01 — Engineering Parameters</div>',
            unsafe_allow_html=True)

with st.form("calculation_form"):

    st.markdown("#### Dam Geometry")

    c1, c2, c3 = st.columns(3)

    with c1:
        H = st.number_input("Tinggi muka air hulu, H (m)",
                            min_value=0.000001, value=32.0, step=0.5)

    with c2:
        Hd = st.number_input("Tinggi bendungan, Hd (m)",
                             min_value=0.000001, value=35.0, step=0.5)

    with c3:
        B = st.number_input("Lebar puncak bendungan, B (m)",
                            min_value=0.000001, value=7.0, step=0.5)

    c4, c5 = st.columns(2)

    with c4:
        cot_beta1 = st.number_input(
            "Kemiringan lereng hulu, cot β1",
            min_value=0.000001, value=2.5, step=0.1
        )

    with c5:
        cot_beta2 = st.number_input(
            "Kemiringan lereng hilir, cot β2",
            min_value=0.000001, value=2.5, step=0.1
        )

    st.divider()
    st.markdown("#### Soil Properties")

    k = st.number_input(
        "Koefisien permeabilitas, k (m/detik)",
        min_value=0.000000001,
        value=0.000004,
        format="%.9f"
    )

    st.divider()
    st.markdown("#### Iteration Parameters")

    c6, c7, c8 = st.columns(3)

    with c6:
        iterasi_maks = st.number_input(
            "Iterasi maksimum", min_value=1, value=100, step=1
        )

    with c7:
        h1_awal = st.number_input(
            "Nilai awal h1 (m)",
            min_value=0.000001, value=0.5, step=0.5
        )

    with c8:
        epsilon = st.number_input(
            "Toleransi kesalahan ε (m)",
            min_value=0.000001, value=0.02,
            format="%.4f"
        )

    st.info("Interval kenaikan h1 ditetapkan sebesar 0,5 meter.")

    calculate = st.form_submit_button(
        "CALCULATE SEEPAGE",
        use_container_width=True
    )


# ==========================================
# CALCULATION PROCESS
# ==========================================

if calculate:

    if H > Hd:
        st.error("Tinggi muka air hulu tidak boleh melebihi tinggi bendungan.")

    elif not (0 < h1_awal < Hd):
        st.error("Nilai awal h1 harus memenuhi 0 < h1 < Hd.")

    else:

        h1 = h1_awal
        kenaikan = 0.5
        iterasi = 0

        solusi = False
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

            except (ValueError, ZeroDivisionError):
                st.error("Perhitungan tidak dapat dilakukan. Periksa parameter.")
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

            h1 += kenaikan
            iterasi += 1

        # ==================================
        # ITERATION TABLE
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-title">02 — Iteration History</div>',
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
                hide_index=True
            )

            st.caption(
                f"Total iterasi yang dilakukan: {len(hasil)}"
            )

        # ==================================
        # FINAL RESULTS
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-title">03 — Result Summary</div>',
            unsafe_allow_html=True
        )

        if solusi:

            st.success("SOLUSI DITEMUKAN — Toleransi kesalahan terpenuhi.")

            def metric_card(label, value, unit):
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                    <div class="metric-unit">{unit}</div>
                </div>
                """, unsafe_allow_html=True)

            a, b, c = st.columns(3)

            with a:
                metric_card("Kedalaman h1", f"{h1:.4f}", "meter")

            with b:
                metric_card("Kedalaman h21", f"{h21:.4f}", "meter")

            with c:
                metric_card("Kedalaman h22", f"{h22:.4f}", "meter")

            a, b, c = st.columns(3)

            with a:
                metric_card("Kedalaman h2", f"{h2:.4f}", "meter")

            with b:
                metric_card("Selisih kesalahan", f"{e:.6f}", "meter")

            with c:
                metric_card("Iterasi", str(iterasi + 1), "iterasi")

            st.markdown(f"""
            <div class="result-card">
                <h2>FINAL SEEPAGE DISCHARGE</h2>
                <div class="value">{q:.4e}</div>
                <p>Debit rembesan q (m³/detik per meter lebar bendungan)</p>
            </div>
            """, unsafe_allow_html=True)

            # ==================================
            # CONVERGENCE GRAPH
            # ==================================

            st.markdown("#### Convergence Analysis")

            grafik = go.Figure()

            grafik.add_trace(go.Scatter(
                x=df["h1 (m)"],
                y=df["h21 (m)"],
                mode="lines+markers",
                name="h21",
                line=dict(color="#176B70", width=3)
            ))

            grafik.add_trace(go.Scatter(
                x=df["h1 (m)"],
                y=df["h22 (m)"],
                mode="lines+markers",
                name="h22",
                line=dict(color="#E49A45", width=3)
            ))

            grafik.update_layout(
                xaxis_title="h1 (m)",
                yaxis_title="Kedalaman aliran (m)",
                template="plotly_white",
                height=400,
                legend=dict(orientation="h", y=1.12),
                margin=dict(l=20, r=20, t=40, b=20)
            )

            st.plotly_chart(grafik, use_container_width=True)

            # ==================================
            # EXPORT RESULTS
            # ==================================

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "DOWNLOAD ITERATION DATA (CSV)",
                data=csv,
                file_name="hasil_iterasi_pavlovsky.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            if h1 >= Hd:
                alasan = "Nilai h1 telah mencapai atau melebihi Hd."
            else:
                alasan = "Jumlah iterasi maksimum telah tercapai."

            st.warning("SOLUSI TIDAK DITEMUKAN")
            st.write(alasan)


# ==========================================
# ABOUT SECTION
# ==========================================

st.divider()

with st.expander("ABOUT THE METHOD — Metode Pavlovsky"):

    st.markdown("""
    **Metode Pavlovsky** digunakan dalam analisis rembesan
    pada bendungan tanah.

    Program ini menggunakan pendekatan **Trial and Error**
    dengan kenaikan nilai h1 sebesar 0,5 meter.

    Proses iterasi dilakukan dengan membandingkan nilai
    kedalaman aliran h21 dan h22 hingga selisih keduanya
    memenuhi toleransi kesalahan yang ditentukan pengguna.

    Debit rembesan dihitung berdasarkan nilai kedalaman
    aliran h2 dan koefisien permeabilitas tanah.
    """)


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <b>PAVLOVSKY | SOIL DAM SEEPAGE ANALYSIS</b><br>
    Civil Engineering Computational Application<br>
    Engineering Analysis • Numerical Computation
</div>
""", unsafe_allow_html=True)
