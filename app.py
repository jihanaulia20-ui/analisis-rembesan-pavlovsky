
import math
import streamlit as st

# ==========================================
# KONFIGURASI HALAMAN WEBSITE
# ==========================================

st.set_page_config(
    page_title="Analisis Rembesan Pavlovsky",
    page_icon="💧",
    layout="wide"
)

st.title("Analisis Rembesan Bendungan Tanah")
st.subheader("Metode Pavlovsky")

st.write(
    "Program perhitungan rembesan bendungan tanah "
    "menggunakan metode Pavlovsky dengan pendekatan "
    "trial and error."
)

st.divider()

# ==========================================
# FORM INPUT DATA
# ==========================================

st.header("1. Input Parameter Bendungan")

with st.form("form_perhitungan"):

    kolom1, kolom2 = st.columns(2)

    with kolom1:
        H = st.number_input(
            "Tinggi muka air hulu, H (m)",
            min_value=0.000001,
            value=32.0,
            step=0.5
        )

        Hd = st.number_input(
            "Tinggi bendungan, Hd (m)",
            min_value=0.000001,
            value=35.0,
            step=0.5
        )

        B = st.number_input(
            "Lebar puncak bendungan, B (m)",
            min_value=0.000001,
            value=7.0,
            step=0.5
        )

        cot_beta1 = st.number_input(
            "Kemiringan lereng hulu, cot beta1",
            min_value=0.000001,
            value=2.5,
            step=0.1
        )

    with kolom2:
        cot_beta2 = st.number_input(
            "Kemiringan lereng hilir, cot beta2",
            min_value=0.000001,
            value=2.5,
            step=0.1
        )

        k = st.number_input(
            "Koefisien permeabilitas, k (m/detik)",
            min_value=0.000000001,
            value=0.000004,
            format="%.9f"
        )

        iterasi_maks = st.number_input(
            "Iterasi maksimum",
            min_value=1,
            value=100,
            step=1
        )

    st.divider()

    st.header("2. Parameter Iterasi")

    kolom3, kolom4 = st.columns(2)

    with kolom3:
        h1_awal = st.number_input(
            "Nilai awal h1 (m)",
            min_value=0.000001,
            value=0.5,
            step=0.5
        )

    with kolom4:
        epsilon = st.number_input(
            "Toleransi kesalahan, epsilon (m)",
            min_value=0.000001,
            value=0.02,
            step=0.01,
            format="%.4f"
        )

    st.info("Kenaikan nilai h1 setiap iterasi ditetapkan sebesar 0,5 m.")

    tombol_hitung = st.form_submit_button(
        "HITUNG REMBESAN",
        use_container_width=True
    )


# ==========================================
# PROSES PERHITUNGAN
# ==========================================

if tombol_hitung:

    if H > Hd:
        st.error("Tinggi muka air hulu (H) tidak boleh melebihi tinggi bendungan (Hd).")

    elif not (0 < h1_awal < Hd):
        st.error("Nilai awal h1 harus memenuhi 0 < h1 < Hd.")

    else:

        iterasi = 0
        h1 = h1_awal
        kenaikan = 0.5

        solusi = False
        h2 = None
        q = None
        tabel_iterasi = []

        # ======================================
        # PERHITUNGAN TRIAL AND ERROR
        # ======================================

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

            except (ValueError, ZeroDivisionError):
                st.error(
                    "Perhitungan tidak dapat dilanjutkan. "
                    "Periksa kembali parameter yang dimasukkan."
                )
                break

            e = abs(h21 - h22)

            memenuhi = e <= epsilon

            keterangan = (
                "Memenuhi toleransi"
                if memenuhi
                else "Belum memenuhi"
            )

            tabel_iterasi.append({
                "Iterasi ke-": iterasi + 1,
                "h1 (m)": round(h1, 4),
                "h21 (m)": round(h21, 4),
                "h22 (m)": round(h22, 4),
                "e (m)": round(e, 6),
                "Keterangan": keterangan
            })

            if memenuhi:
                h2 = (h21 + h22) / 2
                q = (k * h2) / cot_beta2
                solusi = True
                break

            h1 += kenaikan
            iterasi += 1

        # ======================================
        # MENAMPILKAN TABEL ITERASI
        # ======================================

        st.divider()
        st.header("3. Hasil Perhitungan Iterasi")

        if tabel_iterasi:
            st.dataframe(
                tabel_iterasi,
                use_container_width=True,
                hide_index=True
            )

        # ======================================
        # MENAMPILKAN HASIL AKHIR
        # ======================================

        st.divider()
        st.header("4. Hasil Akhir Perhitungan")

        if solusi:

            st.success("Solusi ditemukan! Toleransi kesalahan terpenuhi.")

            kolom_hasil1, kolom_hasil2, kolom_hasil3 = st.columns(3)

            with kolom_hasil1:
                st.metric(
                    "Nilai h1",
                    f"{h1:.4f} m"
                )

                st.metric(
                    "Kedalaman aliran h21",
                    f"{h21:.4f} m"
                )

            with kolom_hasil2:
                st.metric(
                    "Kedalaman aliran h22",
                    f"{h22:.4f} m"
                )

                st.metric(
                    "Kedalaman aliran h2",
                    f"{h2:.4f} m"
                )

            with kolom_hasil3:
                st.metric(
                    "Selisih kesalahan",
                    f"{e:.6f} m"
                )

                st.metric(
                    "Debit rembesan q",
                    f"{q:.4e} m³/detik/m"
                )

            st.write(
                f"**Iterasi yang memenuhi toleransi:** "
                f"Ke-{iterasi + 1}"
            )

        else:

            st.warning(
                "Solusi tidak ditemukan. "
                "Nilai h1 telah mencapai batas tinggi bendungan "
                "atau jumlah iterasi maksimum telah tercapai."
            )

st.divider()

st.caption(
    "Program Analisis Rembesan Bendungan Tanah "
    "Menggunakan Metode Pavlovsky."
)

