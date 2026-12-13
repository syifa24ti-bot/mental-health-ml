"""
app.py - Aplikasi Streamlit
Klasifikasi Kecenderungan Mencari Perawatan Kesehatan Mental pada Pekerja Industri Teknologi
Syifa Nasywa Azzahra | 2455301186 | 3 TI E | Politeknik Caltex Riau
"""
import pandas as pd
import streamlit as st

import pipeline as pl

st.set_page_config(
    page_title="Prediksi Perawatan Kesehatan Mental",
    page_icon="🧠",
    layout="wide",
)

# ---------- gaya visual: pink & hijau modern, kontras jelas, nyaman di mata ----------
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        @keyframes smoothAppear {
            from {
                opacity: 0;
                transform: translateY(8px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #1e293b;
        }

        .stApp {
            background-color: #fcfbf9;
        }

        .block-container {
            padding-top: 1.75rem;
            padding-bottom: 3.5rem;
            max-width: 1080px;
            animation: smoothAppear 0.35s ease-out;
        }

        /* Header / Hero Card */
        .app-hero {
            background: linear-gradient(125deg, #fff5f8 0%, #ffffff 55%, #f0fdf7 100%);
            border: 1px solid #f3d1e0;
            border-radius: 20px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
        }

        .badge-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 0.65rem;
        }

        .pill-rose {
            background-color: #fce7f3;
            color: #9d174d;
            border: 1px solid #fbcfe8;
            font-size: 0.75rem;
            font-weight: 600;
            padding: 0.22rem 0.72rem;
            border-radius: 999px;
        }

        .pill-mint {
            background-color: #dcfce7;
            color: #166534;
            border: 1px solid #bbf7d0;
            font-size: 0.75rem;
            font-weight: 600;
            padding: 0.22rem 0.72rem;
            border-radius: 999px;
        }

        .app-hero h1 {
            font-size: 1.6rem;
            font-weight: 700;
            color: #0f172a;
            letter-spacing: -0.02em;
            line-height: 1.25;
            margin: 0 0 0.4rem 0;
        }

        .app-hero p {
            font-size: 0.88rem;
            color: #475569;
            margin: 0;
            line-height: 1.5;
        }

        /* Stepper / Progress Bar */
        .stepper-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 1rem 1.25rem;
            margin-bottom: 1rem;
            animation: smoothAppear 0.3s ease-out;
        }

        .stepper-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 0.6rem;
        }

        .stepper-title {
            font-size: 0.92rem;
            font-weight: 700;
            color: #0f172a;
        }

        .stepper-sub {
            font-size: 0.8rem;
            color: #64748b;
        }

        .step-track {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.6rem;
        }

        .step-pill {
            padding: 0.55rem 0.8rem;
            border-radius: 12px;
            font-size: 0.82rem;
            font-weight: 600;
            border: 1px solid #e2e8f0;
            background: #f8fafc;
            color: #64748b;
            transition: all 0.2s ease;
        }

        .step-pill.active-pink {
            background: #fdf2f8;
            border-color: #f472b6;
            color: #9d174d;
        }

        .step-pill.active-green {
            background: #f0fdf4;
            border-color: #4ade80;
            color: #166534;
        }

        .step-pill.done {
            background: #ecfdf5;
            border-color: #86efac;
            color: #15803d;
        }

        .group-heading {
            font-size: 0.95rem;
            font-weight: 700;
            color: #0f172a;
            margin: 0 0 0.85rem 0;
            padding-left: 0.65rem;
            border-left: 3.5px solid #ec4899;
        }

        .group-heading.green-accent {
            border-left-color: #10b981;
        }

        /* Card & Input Styling */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 16px !important;
            padding: 0.25rem 0.35rem;
            box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
            animation: smoothAppear 0.3s ease-out;
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: #f9a8d4 !important;
            box-shadow: 0 6px 18px rgba(236, 72, 153, 0.06);
        }

        label, .stSelectbox label, .stNumberInput label {
            color: #334155 !important;
            font-weight: 500 !important;
            font-size: 0.86rem !important;
        }

        /* Tombol */
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 0.55rem 1rem !important;
            transition: transform 0.16s ease, box-shadow 0.16s ease, background-color 0.16s ease !important;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 14px rgba(15, 23, 42, 0.08);
        }

        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #db2777 0%, #be185d 100%) !important;
            border: none !important;
            color: #ffffff !important;
        }

        .stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #be185d 0%, #9d174d 100%) !important;
            box-shadow: 0 8px 18px rgba(219, 39, 119, 0.24) !important;
        }

        /* Tab Utama */
        div[data-testid="stTabs"] button[role="tab"] {
            font-weight: 600 !important;
            font-size: 0.9rem !important;
            color: #64748b !important;
            border-radius: 10px 10px 0 0 !important;
        }

        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
            color: #be185d !important;
            border-bottom-color: #db2777 !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #f7faf8 !important;
            border-right: 1px solid #e2e8f0 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- terjemahan label ----------
ID = {
    "Yes": "Ya", "No": "Tidak", "Maybe": "Mungkin", "Don't know": "Tidak tahu",
    "Not sure": "Tidak yakin", "Some of them": "Sebagian",
    "Never": "Tidak pernah", "Rarely": "Jarang", "Sometimes": "Kadang-kadang", "Often": "Sering",
    "Unknown": "Tidak menjawab / tidak berlaku",
    "Very easy": "Sangat mudah", "Somewhat easy": "Cukup mudah",
    "Somewhat difficult": "Cukup sulit", "Very difficult": "Sangat sulit",
    "Male": "Laki-laki", "Female": "Perempuan", "Other": "Lainnya",
    "More than 1000": "Lebih dari 1000",
}
tr = lambda v: ID.get(v, v)


@st.cache_resource(show_spinner="Menyiapkan model dari data survei...")
def load_bundle():
    return pl.build_bundle()


bundle = load_bundle()
clean = bundle["clean"]


def default_val(col, fallback):
    modes = clean[col].mode()
    return modes[0] if len(modes) > 0 else fallback


# ---------- state form & navigasi ----------
if "form_inputs" not in st.session_state:
    st.session_state.form_inputs = {
        "Age": int(clean["Age"].median()) if "Age" in clean.columns else 30,
        "Gender": default_val("Gender", "Male"),
        "Country_group": "United States",
        "family_history": default_val("family_history", "No"),
        "work_interfere": default_val("work_interfere", "Sometimes"),
        "obs_consequence": default_val("obs_consequence", "No"),
        "no_employees": default_val("no_employees", "26-100"),
        "self_employed": default_val("self_employed", "No"),
        "remote_work": default_val("remote_work", "No"),
        "tech_company": default_val("tech_company", "Yes"),
        "benefits": default_val("benefits", "Yes"),
        "care_options": default_val("care_options", "Not sure"),
        "wellness_program": default_val("wellness_program", "No"),
        "seek_help": default_val("seek_help", "No"),
        "anonymity": default_val("anonymity", "Don't know"),
        "leave": default_val("leave", "Somewhat easy"),
        "mental_health_consequence": default_val("mental_health_consequence", "Maybe"),
        "phys_health_consequence": default_val("phys_health_consequence", "No"),
        "coworkers": default_val("coworkers", "Some of them"),
        "supervisor": default_val("supervisor", "Yes"),
        "mental_health_interview": default_val("mental_health_interview", "No"),
        "phys_health_interview": default_val("phys_health_interview", "Maybe"),
        "mental_vs_physical": default_val("mental_vs_physical", "Don't know"),
    }

if "wizard_step" not in st.session_state:
    st.session_state.wizard_step = 1

if "pred_result" not in st.session_state:
    st.session_state.pred_result = None


def safe_index(options, value):
    return options.index(value) if value in options else 0


# ---------- header ----------
st.markdown(
    """
    <div class="app-hero">
        <div class="badge-row">
            <span class="pill-rose">OSMI Tech Survey</span>
            <span class="pill-mint">● Model Siap Digunakan</span>
        </div>
        <h1>🧠 Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental</h1>
        <p>
            Pekerja industri teknologi · Syifa Nasywa Azzahra · 2455301186 · 3 TI E · Politeknik Caltex Riau
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Catatan penting: Bukan alat diagnosis medis", expanded=False):
    st.write(
        "Aplikasi ini merupakan proyek pembelajaran machine learning untuk membaca pola pada data survei. "
        "Hasil prediksi tidak boleh dijadikan diagnosis klinis maupun dasar keputusan terhadap individu."
    )

# ---------- sidebar ----------
with st.sidebar:
    st.markdown("### Pengaturan Model")
    model_name = st.radio(
        "Pilih algoritma klasifikasi",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression memiliki F1-Score tertinggi pada data uji.",
    )
    st.divider()
    st.caption(
        "Model dilatih ulang dari data survei saat aplikasi dibuka menggunakan alur pemrosesan yang sama "
        "(pembersihan, encoding, pembagian data 80:20, dan scaling)."
    )

# ---------- tab utama ----------
tab1, tab2, tab3 = st.tabs([
    "🎯 Prediksi",
    "📊 Performa Model",
    "📘 Tentang Proyek",
])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    fi = st.session_state.form_inputs
    step = st.session_state.wizard_step

    s1_cls = "active-pink" if step == 1 else "done"
    s2_cls = "active-green" if step == 2 else "step-pill"

    st.markdown(
        f"""
        <div class="stepper-card">
            <div class="stepper-top">
                <div>
                    <div class="stepper-title">Alur Pengisian Data Responden</div>
                    <div class="stepper-sub">Dipisah menjadi 2 langkah singkat agar tidak menumpuk di satu layar.</div>
                </div>
                <div class="stepper-sub">Langkah <strong>{step}</strong> dari <strong>2</strong></div>
            </div>
            <div class="step-track">
                <div class="step-pill {s1_cls}">1. Profil &amp; Riwayat Utama</div>
                <div class="step-pill {s2_cls}">2. Lingkungan Kerja &amp; Keterbukaan</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if step == 1:
        with st.container(border=True):
            st.markdown('<div class="group-heading">Profil Responden</div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3, gap="medium")
            g_opts = ["Male", "Female", "Other"]
            cg_opts = ["United States", "United Kingdom", "Canada", "Germany", "Other"]

            fi["Age"] = c1.number_input(
                "Usia (tahun)",
                min_value=18,
                max_value=80,
                value=int(fi["Age"]) if 18 <= int(fi["Age"]) <= 80 else 30,
            )
            fi["Gender"] = c2.selectbox(
                "Gender",
                g_opts,
                index=safe_index(g_opts, fi["Gender"]),
                format_func=tr,
            )
            fi["Country_group"] = c3.selectbox(
                "Negara",
                cg_opts,
                index=safe_index(cg_opts, fi["Country_group"]),
                format_func=tr,
            )

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="group-heading green-accent">Riwayat &amp; Dampak di Tempat Kerja</div>', unsafe_allow_html=True)
            r1, r2, r3 = st.columns(3, gap="medium")
            yn_opts = ["No", "Yes"]
            wi_opts = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]

            fi["family_history"] = r1.selectbox(
                "Ada riwayat kesehatan mental di keluarga?",
                yn_opts,
                index=safe_index(yn_opts, fi["family_history"]),
                format_func=tr,
            )
            fi["work_interfere"] = r2.selectbox(
                "Seberapa sering mengganggu pekerjaan?",
                wi_opts,
                index=safe_index(wi_opts, fi["work_interfere"]),
                format_func=tr,
                help="Fitur paling dominan dalam memengaruhi hasil prediksi model.",
            )
            fi["obs_consequence"] = r3.selectbox(
                "Pernah melihat dampak negatif di tempat kerja?",
                yn_opts,
                index=safe_index(yn_opts, fi["obs_consequence"]),
                format_func=tr,
            )

        st.markdown("<br>", unsafe_allow_html=True)
        _, btn_col = st.columns([2, 1])
        if btn_col.button("Lanjut ke Langkah 2 →", type="primary", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()

    else:
        back_col, _ = st.columns([1.2, 3])
        if back_col.button("← Kembali ke Langkah 1", use_container_width=True):
            st.session_state.wizard_step = 1
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        sub1, sub2 = st.tabs([
            "🏢 Lingkungan & Dukungan Perusahaan",
            "💬 Pandangan Keterbukaan",
        ])

        yn_opts = ["No", "Yes"]
        ynd_opts = ["Yes", "No", "Don't know"]
        ymn_opts = ["Yes", "No", "Maybe"]
        ysn_opts = ["Yes", "No", "Some of them"]
        emp_opts = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
        co_opts = ["Yes", "No", "Not sure"]
        lv_opts = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]
        mvp_opts = ["Yes", "No", "Don't know"]

        with sub1:
            with st.container(border=True):
                st.markdown('<div class="group-heading green-accent">Lingkungan Kerja &amp; Kebijakan</div>', unsafe_allow_html=True)
                e1, e2, e3 = st.columns(3, gap="medium")
                fi["no_employees"] = e1.selectbox(
                    "Jumlah karyawan perusahaan",
                    emp_opts,
                    index=safe_index(emp_opts, fi["no_employees"]),
                    format_func=tr,
                )
                fi["self_employed"] = e2.selectbox(
                    "Bekerja mandiri (self-employed)?",
                    yn_opts,
                    index=safe_index(yn_opts, fi["self_employed"]),
                    format_func=tr,
                )
                fi["remote_work"] = e3.selectbox(
                    "Bekerja jarak jauh (remote)?",
                    yn_opts,
                    index=safe_index(yn_opts, fi["remote_work"]),
                    format_func=tr,
                )

                e4, e5, e6 = st.columns(3, gap="medium")
                fi["tech_company"] = e4.selectbox(
                    "Perusahaan bergerak di bidang teknologi?",
                    yn_opts,
                    index=safe_index(yn_opts, fi["tech_company"]),
                    format_func=tr,
                )
                fi["benefits"] = e5.selectbox(
                    "Ada manfaat kesehatan mental?",
                    ynd_opts,
                    index=safe_index(ynd_opts, fi["benefits"]),
                    format_func=tr,
                )
                fi["care_options"] = e6.selectbox(
                    "Mengetahui pilihan perawatan yang tersedia?",
                    co_opts,
                    index=safe_index(co_opts, fi["care_options"]),
                    format_func=tr,
                )

                e7, e8, e9 = st.columns(3, gap="medium")
                fi["wellness_program"] = e7.selectbox(
                    "Ada program wellness?",
                    ynd_opts,
                    index=safe_index(ynd_opts, fi["wellness_program"]),
                    format_func=tr,
                )
                fi["seek_help"] = e8.selectbox(
                    "Ada informasi sumber bantuan?",
                    ynd_opts,
                    index=safe_index(ynd_opts, fi["seek_help"]),
                    format_func=tr,
                )
                fi["anonymity"] = e9.selectbox(
                    "Anonimitas terjaga saat memakai layanan?",
                    ynd_opts,
                    index=safe_index(ynd_opts, fi["anonymity"]),
                    format_func=tr,
                )

                fi["leave"] = st.selectbox(
                    "Kemudahan cuti untuk kesehatan mental",
                    lv_opts,
                    index=safe_index(lv_opts, fi["leave"]),
                    format_func=tr,
                )

        with sub2:
            with st.container(border=True):
                st.markdown('<div class="group-heading">Keterbukaan &amp; Persepsi Sosial</div>', unsafe_allow_html=True)
                o1, o2, o3 = st.columns(3, gap="medium")
                fi["mental_health_consequence"] = o1.selectbox(
                    "Membahas kesehatan mental berdampak negatif?",
                    ymn_opts,
                    index=safe_index(ymn_opts, fi["mental_health_consequence"]),
                    format_func=tr,
                )
                fi["phys_health_consequence"] = o2.selectbox(
                    "Membahas kesehatan fisik berdampak negatif?",
                    ymn_opts,
                    index=safe_index(ymn_opts, fi["phys_health_consequence"]),
                    format_func=tr,
                )
                fi["coworkers"] = o3.selectbox(
                    "Mau membicarakan dengan rekan kerja?",
                    ysn_opts,
                    index=safe_index(ysn_opts, fi["coworkers"]),
                    format_func=tr,
                )

                o4, o5, o6 = st.columns(3, gap="medium")
                fi["supervisor"] = o4.selectbox(
                    "Mau membicarakan dengan atasan?",
                    ysn_opts,
                    index=safe_index(ysn_opts, fi["supervisor"]),
                    format_func=tr,
                )
                fi["mental_health_interview"] = o5.selectbox(
                    "Membahas kesehatan mental saat wawancara?",
                    ymn_opts,
                    index=safe_index(ymn_opts, fi["mental_health_interview"]),
                    format_func=tr,
                )
                fi["phys_health_interview"] = o6.selectbox(
                    "Membahas kesehatan fisik saat wawancara?",
                    ymn_opts,
                    index=safe_index(ymn_opts, fi["phys_health_interview"]),
                    format_func=tr,
                )

                fi["mental_vs_physical"] = st.selectbox(
                    "Perusahaan memperlakukan kesehatan mental sama pentingnya dengan kesehatan fisik?",
                    mvp_opts,
                    index=safe_index(mvp_opts, fi["mental_vs_physical"]),
                    format_func=tr,
                )

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("✨ Prediksi Sekarang", type="primary", use_container_width=True):
            proba, contrib = pl.predict_one(bundle, model_name, dict(fi))
            st.session_state.pred_result = {
                "proba": float(proba),
                "contrib": contrib,
                "model_name": model_name,
            }

    # Hasil Prediksi
    if st.session_state.pred_result is not None:
        res = st.session_state.pred_result
        proba = res["proba"]
        contrib = res["contrib"]
        used_model = res["model_name"]
        label = (
            "Cenderung PERNAH mencari perawatan (Yes)"
            if proba >= 0.5
            else "Cenderung BELUM pernah mencari perawatan (No)"
        )

        st.markdown("<br>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">Hasil Prediksi</div>', unsafe_allow_html=True)
            m1, m2 = st.columns(2, gap="medium")
            m1.metric("Peluang kelas Yes", f"{proba * 100:.1f}%", border=True)
            m2.metric("Peluang kelas No", f"{(1 - proba) * 100:.1f}%", border=True)
            st.progress(proba)
            (st.success if proba >= 0.5 else st.info)(f"{label} · Model: {used_model}")
            st.caption("Perkiraan berdasarkan pola data survei, bukan diagnosis medis.")

            if contrib is not None:
                with st.expander("Lihat faktor paling berpengaruh pada prediksi ini"):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(top)
                    st.caption("Nilai positif mendorong ke Yes; nilai negatif mendorong ke No.")

# ==================== TAB 2: PERFORMA MODEL ====================
with tab2:
    sub_p1, sub_p2 = st.tabs([
        "📈 Metrik & Confusion Matrix",
        "🔍 Fitur & Eksperimen WI",
    ])

    with sub_p1:
        with st.container(border=True):
            st.markdown('<div class="group-heading">Ringkasan Data &amp; Evaluasi Model</div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3, gap="medium")
            c1.metric("Data Latih", f"{bundle['shape']['train'][0]:,}", border=True)
            c2.metric("Data Uji", f"{bundle['shape']['test'][0]:,}", border=True)
            c3.metric("Jumlah Fitur", f"{bundle['shape']['train'][1]:,}", border=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.dataframe(bundle["metrics"].round(4), use_container_width=True)

        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">Confusion Matrix (Baris = Aktual, Kolom = Prediksi)</div>', unsafe_allow_html=True)
            cols = st.columns(3, gap="medium")
            for col, (name, cm) in zip(cols, bundle["cms"].items()):
                with col:
                    st.caption(f"**{name}**")
                    st.dataframe(
                        pd.DataFrame(
                            cm,
                            index=["Aktual No", "Aktual Yes"],
                            columns=["Prediksi No", "Prediksi Yes"],
                        ),
                        use_container_width=True,
                    )

    with sub_p2:
        with st.container(border=True):
            st.markdown('<div class="group-heading">Eksperimen Tanpa Fitur `work_interfere`</div>', unsafe_allow_html=True)
            cmp = pd.DataFrame({
                "Accuracy (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
                "Accuracy (Tanpa WI)": bundle["no_wi"]["Accuracy"],
                "F1-Score (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
                "F1-Score (Tanpa WI)": bundle["no_wi"]["F1-Score"],
            }).round(4)
            st.dataframe(cmp, use_container_width=True)
            st.caption("Tanpa `work_interfere`, performa turun cukup signifikan.")

        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">10 Fitur Paling Berpengaruh</div>', unsafe_allow_html=True)
            a, b = st.columns(2, gap="medium")
            coef = bundle["coef"]
            with a:
                st.caption("**Logistic Regression** (koefisien)")
                st.bar_chart(coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values())
            with b:
                st.caption("**Random Forest** (feature importance)")
                st.bar_chart(bundle["imp"].sort_values(ascending=False).head(10).sort_values())

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    t_info, t_limit = st.tabs(["📌 Informasi Proyek", "⚠️ Keterbatasan"])
    with t_info:
        with st.container(border=True):
            st.markdown('<div class="group-heading">Tentang Proyek</div>', unsafe_allow_html=True)
            st.markdown(
                """
                - **Tujuan:** Memprediksi kecenderungan pekerja industri teknologi mencari perawatan kesehatan mental (`treatment`: Yes / No).
                - **Dataset:** Mental Health in Tech Survey (OSMI) di Kaggle (1.259 responden, 27 atribut, lisensi CC BY-SA 4.0).
                - **Alur:** Data Acquisition → Exploration → Cleaning → Feature Engineering → Training → Prediksi → Evaluasi → Deployment.
                - **Model:** Logistic Regression dan Random Forest dibandingkan dengan baseline (Dummy Classifier).
                """
            )
            st.caption("Sumber data: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")

    with t_limit:
        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">Keterbatasan Model &amp; Data</div>', unsafe_allow_html=True)
            st.markdown(
                """
                - Data bersifat *self-reported* dari survei OSMI (2014–awal 2016) dan belum tentu mewakili seluruh pekerja teknologi.
                - Ukuran dataset relatif kecil sehingga nilai metrik dapat bergeser pada pembagian data yang berbeda.
                - Hubungan antar-fitur bersifat asosiatif pada data survei, bukan hubungan sebab-akibat maupun diagnosis medis.
                """
            )