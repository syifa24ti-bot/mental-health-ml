"""
app.py - Aplikasi Streamlit
Klasifikasi Kecenderungan Mencari Perawatan Kesehatan Mental pada Pekerja Industri Teknologi
Syifa Nasywa Azzahra | 2455301186 | 3 TI E | Politeknik Caltex Riau
"""
import pandas as pd
import streamlit as st

import pipeline as pl

st.set_page_config(
    page_title="MindCare Tech · Prediksi Kesehatan Mental",
    page_icon="🌸",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------- CUSTOM CSS: LUXURY PASTEL GLASSMORPHISM ----------
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        @keyframes floatIn {
            from { opacity: 0; transform: translateY(14px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes pulseGlow {
            0%, 100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.4); }
            50% { box-shadow: 0 0 0 6px rgba(16, 185, 129, 0); }
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #1e1b4b;
        }

        /* Background Mesh Gradient Mewah (Tidak Polos!) */
        .stApp {
            background-color: #fdf8fa;
            background-image: 
                radial-gradient(at 0% 0%, rgba(251, 207, 232, 0.55) 0px, transparent 50%),
                radial-gradient(at 100% 0%, rgba(221, 214, 254, 0.55) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(167, 243, 208, 0.45) 0px, transparent 50%),
                radial-gradient(at 0% 100%, rgba(254, 215, 170, 0.35) 0px, transparent 50%);
            background-attachment: fixed;
        }

        /* Sembunyikan garis merah/pelangi bawaan Streamlit di atas */
        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 4.5rem;
            max-width: 900px;
            animation: floatIn 0.5s cubic-bezier(0.16, 1, 0.3, 1);
        }

        /* Hero Banner Utama */
        .hero-card {
            background: rgba(255, 255, 255, 0.82);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border: 1.5px solid rgba(255, 255, 255, 0.95);
            border-radius: 28px;
            padding: 2rem 2.2rem;
            margin-bottom: 1.6rem;
            box-shadow: 
                0 20px 40px -15px rgba(225, 29, 72, 0.12),
                0 4px 12px rgba(15, 23, 42, 0.03);
            position: relative;
            overflow: hidden;
        }

        .hero-card::before {
            content: "";
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 5px;
            background: linear-gradient(90deg, #f43f5e, #a855f7, #10b981);
        }

        .pill-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-bottom: 1rem;
        }

        .pill {
            font-size: 0.74rem;
            font-weight: 700;
            padding: 0.32rem 0.9rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            letter-spacing: 0.02em;
        }

        .pill-rose {
            background: linear-gradient(135deg, #ffe4e6 0%, #fecdd3 100%);
            color: #be123c;
        }

        .pill-violet {
            background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%);
            color: #6b21a8;
        }

        .pill-mint {
            background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
            color: #065f46;
        }

        .dot-live {
            width: 7px;
            height: 7px;
            background-color: #10b981;
            border-radius: 50%;
            display: inline-block;
            animation: pulseGlow 2s infinite;
        }

        .hero-title {
            font-family: 'Outfit', sans-serif;
            font-size: 1.72rem;
            font-weight: 800;
            background: linear-gradient(135deg, #1e1b4b 0%, #9f1239 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.25;
            margin: 0 0 0.6rem 0;
        }

        .hero-meta {
            font-size: 0.86rem;
            color: #475569;
            font-weight: 500;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.5rem;
        }

        /* Stepper 3 Langkah */
        .stepper-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.85rem;
            margin-bottom: 1.5rem;
        }

        .step-box {
            background: rgba(255, 255, 255, 0.72);
            backdrop-filter: blur(10px);
            border: 1.5px solid rgba(226, 232, 240, 0.9);
            border-radius: 18px;
            padding: 0.85rem 1rem;
            text-align: center;
            transition: all 0.25s ease;
        }

        .step-num {
            font-size: 0.7rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #94a3b8;
            display: block;
            margin-bottom: 0.15rem;
        }

        .step-label {
            font-size: 0.85rem;
            font-weight: 700;
            color: #64748b;
        }

        .step-box.active {
            background: #ffffff;
            border-color: #f43f5e;
            box-shadow: 0 10px 25px -5px rgba(244, 63, 94, 0.18);
            transform: translateY(-2px);
        }
        .step-box.active .step-num { color: #e11d48; }
        .step-box.active .step-label { color: #1e1b4b; }

        .step-box.done {
            background: rgba(236, 253, 245, 0.9);
            border-color: #34d399;
        }
        .step-box.done .step-num { color: #059669; }
        .step-box.done .step-label { color: #065f46; }

        /* Card Form Glassmorphism */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(255, 255, 255, 0.88) !important;
            backdrop-filter: blur(14px) !important;
            border: 1.5px solid rgba(255, 255, 255, 0.95) !important;
            border-radius: 24px !important;
            padding: 1.15rem 1.25rem !important;
            box-shadow: 0 14px 34px -10px rgba(30, 27, 75, 0.06) !important;
            margin-bottom: 1rem;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .card-header-title {
            font-family: 'Outfit', sans-serif;
            font-size: 1.15rem;
            font-weight: 700;
            color: #1e1b4b;
            margin: 0 0 0.2rem 0;
        }

        .card-header-sub {
            font-size: 0.83rem;
            color: #64748b;
            margin: 0 0 1.2rem 0;
        }

        /* Label & Input Styling */
        label, .stSelectbox label, .stNumberInput label {
            color: #334155 !important;
            font-weight: 600 !important;
            font-size: 0.84rem !important;
        }

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div {
            border-radius: 14px !important;
            border: 1.5px solid #e2e8f0 !important;
            background-color: #ffffff !important;
            transition: all 0.2s ease !important;
        }

        div[data-baseweb="select"] > div:hover,
        div[data-baseweb="input"] > div:hover {
            border-color: #fda4af !important;
        }

        /* Tombol Utama & Sekunder */
        .stButton > button {
            border-radius: 15px !important;
            font-weight: 700 !important;
            font-size: 0.88rem !important;
            padding: 0.68rem 1.3rem !important;
            transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1) !important;
        }

        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #f43f5e 0%, #be123c 100%) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 8px 20px -4px rgba(225, 29, 72, 0.35) !important;
        }

        .stButton > button[kind="primary"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 26px -4px rgba(225, 29, 72, 0.45) !important;
        }

        .stButton > button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.9) !important;
            border: 1.5px solid #e2e8f0 !important;
            color: #475569 !important;
        }

        .stButton > button[kind="secondary"]:hover {
            border-color: #f43f5e !important;
            color: #e11d48 !important;
        }

        /* Kartu Hasil Prediksi */
        .outcome-card {
            border-radius: 24px;
            padding: 1.75rem 2rem;
            margin: 1.2rem 0 1rem 0;
            border: 2px solid;
            position: relative;
            overflow: hidden;
            animation: floatIn 0.4s ease-out;
        }

        .outcome-yes {
            background: linear-gradient(135deg, #fff1f2 0%, #ffffff 60%, #fdf2f8 100%);
            border-color: #fb7185;
            box-shadow: 0 16px 36px -10px rgba(244, 63, 94, 0.2);
        }

        .outcome-no {
            background: linear-gradient(135deg, #ecfdf5 0%, #ffffff 60%, #f0fdf4 100%);
            border-color: #34d399;
            box-shadow: 0 16px 36px -10px rgba(16, 185, 129, 0.2);
        }

        .outcome-badge {
            font-size: 0.74rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            margin-bottom: 0.45rem;
        }

        .outcome-headline {
            font-family: 'Outfit', sans-serif;
            font-size: 1.38rem;
            font-weight: 800;
            color: #0f172a;
            margin-bottom: 0.65rem;
        }

        .prob-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.75rem;
            margin-top: 0.85rem;
        }

        .prob-box {
            background: rgba(255, 255, 255, 0.85);
            border: 1px solid rgba(226, 232, 240, 0.8);
            border-radius: 14px;
            padding: 0.65rem 0.95rem;
        }

        /* Tab Navigasi Pill */
        div[data-testid="stTabs"] button[role="tab"] {
            font-weight: 700 !important;
            font-size: 0.9rem !important;
            padding: 0.7rem 1.2rem !important;
            border-radius: 12px 12px 0 0 !important;
            color: #64748b !important;
        }

        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
            color: #e11d48 !important;
            border-bottom-color: #e11d48 !important;
            background: rgba(255, 255, 255, 0.5) !important;
        }

        /* Sidebar Aesthetic */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(255, 241, 242, 0.92) 0%, rgba(245, 243, 255, 0.92) 55%, rgba(236, 253, 245, 0.92) 100%) !important;
            border-right: 1.5px solid rgba(255, 255, 255, 0.9) !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- TERJEMAHAN LABEL ----------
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


@st.cache_resource(show_spinner="Menyiapkan model dari data survei OSMI...")
def load_bundle():
    return pl.build_bundle()


bundle = load_bundle()
clean = bundle["clean"]


def default_val(col, fallback):
    modes = clean[col].mode()
    return modes[0] if len(modes) > 0 else fallback


# ---------- SESSION STATE ----------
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


# ---------- HERO BANNER ----------
st.markdown(
    """
    <div class="hero-card">
        <div class="pill-row">
            <span class="pill pill-rose">🌸 OSMI Tech Mental Health</span>
            <span class="pill pill-violet">✨ Machine Learning Classifier</span>
            <span class="pill pill-mint"><span class="dot-live"></span> Model Siap Digunakan</span>
        </div>
        <h1 class="hero-title">Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental</h1>
        <div class="hero-meta">
            <span>👩‍💻 <strong>Syifa Nasywa Azzahra</strong></span>
            <span>·</span>
            <span>2455301186</span>
            <span>·</span>
            <span>3 TI E</span>
            <span>·</span>
            <span>Politeknik Caltex Riau</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("### 🌸 MindCare Tech")
    st.caption("Panel Kontrol & Konfigurasi Model")
    st.divider()

    model_name = st.radio(
        "Pilih Algoritma Klasifikasi:",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression memiliki F1-Score tertinggi pada data uji.",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Mulai Ulang Simulasi", use_container_width=True):
        st.session_state.wizard_step = 1
        st.session_state.pred_result = None
        st.rerun()

    st.divider()
    st.info(
        "**Catatan Edukasi**\n\n"
        "Aplikasi ini adalah proyek pembelajaran *machine learning* berbasis data survei, "
        "**bukan alat diagnosis medis**."
    )

# ---------- TAB UTAMA ----------
tab1, tab2, tab3 = st.tabs([
    "✨ Simulasi Prediksi",
    "📊 Evaluasi Model",
    "📘 Tentang Proyek",
])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    fi = st.session_state.form_inputs
    step = st.session_state.wizard_step

    def step_cls(target):
        if step == target:
            return "step-box active"
        elif step > target:
            return "step-box done"
        return "step-box"

    st.markdown(
        f"""
        <div class="stepper-grid">
            <div class="{step_cls(1)}">
                <span class="step-num">Langkah 01</span>
                <span class="step-label">👤 Profil &amp; Riwayat</span>
            </div>
            <div class="{step_cls(2)}">
                <span class="step-num">Langkah 02</span>
                <span class="step-label">🏢 Lingkungan Kerja</span>
            </div>
            <div class="{step_cls(3)}">
                <span class="step-num">Langkah 03</span>
                <span class="step-label">💬 Keterbukaan &amp; Hasil</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    yn_opts = ["No", "Yes"]
    ynd_opts = ["Yes", "No", "Don't know"]
    ymn_opts = ["Yes", "No", "Maybe"]
    ysn_opts = ["Yes", "No", "Some of them"]

    # --- LANGKAH 1 ---
    if step == 1:
        with st.container(border=True):
            st.markdown('<div class="card-header-title">👤 Profil Dasar &amp; Riwayat Utama</div>', unsafe_allow_html=True)
            st.markdown('<div class="card-header-sub">Lengkapi data demografi singkat dan faktor riwayat yang paling berpengaruh.</div>', unsafe_allow_html=True)

            g_opts = ["Male", "Female", "Other"]
            cg_opts = ["United States", "United Kingdom", "Canada", "Germany", "Other"]
            wi_opts = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]

            c1, c2 = st.columns(2, gap="large")
            fi["Age"] = c1.number_input(
                "Usia (tahun)",
                min_value=18,
                max_value=80,
                value=int(fi["Age"]) if 18 <= int(fi["Age"]) <= 80 else 30,
            )
            fi["Gender"] = c2.selectbox("Gender", g_opts, index=safe_index(g_opts, fi["Gender"]), format_func=tr)

            c3, c4 = st.columns(2, gap="large")
            fi["Country_group"] = c3.selectbox("Negara tempat tinggal", cg_opts, index=safe_index(cg_opts, fi["Country_group"]), format_func=tr)
            fi["family_history"] = c4.selectbox("Riwayat kesehatan mental di keluarga?", yn_opts, index=safe_index(yn_opts, fi["family_history"]), format_func=tr)

            c5, c6 = st.columns(2, gap="large")
            fi["work_interfere"] = c5.selectbox(
                "Seberapa sering mengganggu pekerjaan?",
                wi_opts,
                index=safe_index(wi_opts, fi["work_interfere"]),
                format_func=tr,
                help="Fitur paling dominan dalam memengaruhi hasil prediksi.",
            )
            fi["obs_consequence"] = c6.selectbox("Pernah melihat dampak negatif pada rekan?", yn_opts, index=safe_index(yn_opts, fi["obs_consequence"]), format_func=tr)

        _, next_col = st.columns([2.1, 1])
        if next_col.button("Lanjut ke Langkah 2 →", type="primary", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()

    # --- LANGKAH 2 ---
    elif step == 2:
        with st.container(border=True):
            st.markdown('<div class="card-header-title">🏢 Lingkungan &amp; Dukungan Perusahaan</div>', unsafe_allow_html=True)
            st.markdown('<div class="card-header-sub">Kondisi tempat kerja serta fasilitas kesehatan mental yang disediakan perusahaan.</div>', unsafe_allow_html=True)

            emp_opts = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
            co_opts = ["Yes", "No", "Not sure"]
            lv_opts = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]

            e1, e2 = st.columns(2, gap="large")
            fi["no_employees"] = e1.selectbox("Jumlah karyawan perusahaan", emp_opts, index=safe_index(emp_opts, fi["no_employees"]), format_func=tr)
            fi["tech_company"] = e2.selectbox("Perusahaan bidang teknologi?", yn_opts, index=safe_index(yn_opts, fi["tech_company"]), format_func=tr)

            e3, e4 = st.columns(2, gap="large")
            fi["self_employed"] = e3.selectbox("Bekerja mandiri (self-employed)?", yn_opts, index=safe_index(yn_opts, fi["self_employed"]), format_func=tr)
            fi["remote_work"] = e4.selectbox("Bekerja jarak jauh (remote)?", yn_opts, index=safe_index(yn_opts, fi["remote_work"]), format_func=tr)

            e5, e6 = st.columns(2, gap="large")
            fi["benefits"] = e5.selectbox("Ada manfaat kesehatan mental?", ynd_opts, index=safe_index(ynd_opts, fi["benefits"]), format_func=tr)
            fi["care_options"] = e6.selectbox("Tahu opsi perawatan yang tersedia?", co_opts, index=safe_index(co_opts, fi["care_options"]), format_func=tr)

            e7, e8 = st.columns(2, gap="large")
            fi["wellness_program"] = e7.selectbox("Ada program wellness perusahaan?", ynd_opts, index=safe_index(ynd_opts, fi["wellness_program"]), format_func=tr)
            fi["seek_help"] = e8.selectbox("Ada informasi sumber bantuan?", ynd_opts, index=safe_index(ynd_opts, fi["seek_help"]), format_func=tr)

            e9, e10 = st.columns(2, gap="large")
            fi["anonymity"] = e9.selectbox("Anonimitas terjaga saat melapor?", ynd_opts, index=safe_index(ynd_opts, fi["anonymity"]), format_func=tr)
            fi["leave"] = e10.selectbox("Kemudahan mengajukan cuti mental", lv_opts, index=safe_index(lv_opts, fi["leave"]), format_func=tr)

        b_col, _, n_col = st.columns([1, 1.1, 1])
        if b_col.button("← Kembali", use_container_width=True):
            st.session_state.wizard_step = 1
            st.rerun()
        if n_col.button("Lanjut ke Langkah 3 →", type="primary", use_container_width=True):
            st.session_state.wizard_step = 3
            st.rerun()

    # --- LANGKAH 3 ---
    else:
        with st.container(border=True):
            st.markdown('<div class="card-header-title">💬 Keterbukaan &amp; Persepsi Sosial</div>', unsafe_allow_html=True)
            st.markdown('<div class="card-header-sub">Pandangan pribadi mengenai kenyamanan berdiskusi soal kesehatan mental di kantor.</div>', unsafe_allow_html=True)

            mvp_opts = ["Yes", "No", "Don't know"]

            o1, o2 = st.columns(2, gap="large")
            fi["coworkers"] = o1.selectbox("Nyaman berdiskusi dengan rekan kerja?", ysn_opts, index=safe_index(ysn_opts, fi["coworkers"]), format_func=tr)
            fi["supervisor"] = o2.selectbox("Nyaman berdiskusi dengan atasan?", ysn_opts, index=safe_index(ysn_opts, fi["supervisor"]), format_func=tr)

            o3, o4 = st.columns(2, gap="large")
            fi["mental_health_consequence"] = o3.selectbox("Bahas kesehatan mental berdampak buruk?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_consequence"]), format_func=tr)
            fi["phys_health_consequence"] = o4.selectbox("Bahas kesehatan fisik berdampak buruk?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_consequence"]), format_func=tr)

            o5, o6 = st.columns(2, gap="large")
            fi["mental_health_interview"] = o5.selectbox("Bahas kesehatan mental saat wawancara?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_interview"]), format_func=tr)
            fi["phys_health_interview"] = o6.selectbox("Bahas kesehatan fisik saat wawancara?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_interview"]), format_func=tr)

            fi["mental_vs_physical"] = st.selectbox(
                "Apakah perusahaan menganggap kesehatan mental sepenting kesehatan fisik?",
                mvp_opts,
                index=safe_index(mvp_opts, fi["mental_vs_physical"]),
                format_func=tr,
            )

        b_col, _, p_col = st.columns([1, 0.7, 1.5])
        if b_col.button("← Kembali", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()
        if p_col.button("✨ Analisis & Prediksi Sekarang", type="primary", use_container_width=True):
            proba, contrib = pl.predict_one(bundle, model_name, dict(fi))
            st.session_state.pred_result = {
                "proba": float(proba),
                "contrib": contrib,
                "model_name": model_name,
            }

        # --- KARTU HASIL PREDIKSI ---
        if st.session_state.pred_result is not None:
            res = st.session_state.pred_result
            proba = res["proba"]
            contrib = res["contrib"]
            used_model = res["model_name"]
            is_yes = proba >= 0.5

            card_cls = "outcome-yes" if is_yes else "outcome-no"
            tag_color = "#e11d48" if is_yes else "#059669"
            icon = "💗" if is_yes else "🌿"
            headline = (
                f"{icon} Cenderung PERNAH mencari perawatan (Yes)"
                if is_yes
                else f"{icon} Cenderung BELUM pernah mencari perawatan (No)"
            )

            st.markdown(
                f"""
                <div class="outcome-card {card_cls}">
                    <div class="outcome-badge" style="color: {tag_color};">Hasil Klasifikasi · {used_model}</div>
                    <div class="outcome-headline">{headline}</div>
                    <div class="prob-grid">
                        <div class="prob-box">
                            <div style="font-size: 0.74rem; color: #64748b; font-weight: 600;">Probabilitas Mencari Perawatan (Yes)</div>
                            <div style="font-size: 1.25rem; font-weight: 800; color: #e11d48;">{proba * 100:.1f}%</div>
                        </div>
                        <div class="prob-box">
                            <div style="font-size: 0.74rem; color: #64748b; font-weight: 600;">Probabilitas Tidak Mencari (No)</div>
                            <div style="font-size: 1.25rem; font-weight: 800; color: #059669;">{(1 - proba) * 100:.1f}%</div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(proba)

            if contrib is not None:
                with st.expander("🔍 Lihat 8 faktor yang paling memengaruhi hasil prediksi ini", expanded=True):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(top, color="#f43f5e")
                    st.caption("Nilai positif mendorong prediksi ke arah 'Yes'; nilai negatif mendorong ke arah 'No'.")

# ==================== TAB 2: EVALUASI MODEL ====================
with tab2:
    with st.container(border=True):
        st.markdown('<div class="card-header-title">📈 Ringkasan Dataset &amp; Metrik Evaluasi</div>', unsafe_allow_html=True)
        st.markdown('<div class="card-header-sub">Perbandingan performa model pada pembagian data latih dan uji (80:20).</div>', unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3, gap="medium")
        c1.metric("Data Latih", f"{bundle['shape']['train'][0]:,}")
        c2.metric("Data Uji", f"{bundle['shape']['test'][0]:,}")
        c3.metric("Total Fitur", f"{bundle['shape']['train'][1]:,}")

        st.markdown("<br>", unsafe_allow_html=True)
        st.dataframe(bundle["metrics"].round(4), use_container_width=True)

    with st.container(border=True):
        st.markdown('<div class="card-header-title">🧩 Confusion Matrix</div>', unsafe_allow_html=True)
        st.markdown('<div class="card-header-sub">Baris menunjukkan label aktual dan kolom menunjukkan hasil prediksi model.</div>', unsafe_allow_html=True)

        cols = st.columns(3, gap="medium")
        for col, (name, cm) in zip(cols, bundle["cms"].items()):
            with col:
                st.caption(f"**{name}**")
                st.dataframe(
                    pd.DataFrame(
                        cm,
                        index=["Aktual No", "Aktual Yes"],
                        columns=["Pred No", "Pred Yes"],
                    ),
                    use_container_width=True,
                )

    with st.expander("🧪 Analisis Lanjutan: Dampak Fitur `work_interfere` & Feature Importance"):
        st.markdown("**Eksperimen Tanpa Fitur `work_interfere`**")
        cmp = pd.DataFrame({
            "Acc (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
            "Acc (Tanpa WI)": bundle["no_wi"]["Accuracy"],
            "F1 (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
            "F1 (Tanpa WI)": bundle["no_wi"]["F1-Score"],
        }).round(4)
        st.dataframe(cmp, use_container_width=True)

        st.divider()
        a, b = st.columns(2, gap="large")
        coef = bundle["coef"]
        with a:
            st.caption("**Top 10 Koefisien Logistic Regression**")
            st.bar_chart(coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(), color="#f43f5e")
        with b:
            st.caption("**Top 10 Feature Importance Random Forest**")
            st.bar_chart(bundle["imp"].sort_values(ascending=False).head(10).sort_values(), color="#10b981")

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    with st.container(border=True):
        st.markdown('<div class="card-header-title">📘 Ringkasan Proyek</div>', unsafe_allow_html=True)
        st.markdown(
            """
- **Tujuan:** Memprediksi kecenderungan pekerja industri teknologi mencari perawatan kesehatan mental (`treatment`: Yes / No).
- **Dataset:** *Mental Health in Tech Survey (OSMI)* — 1.259 responden, 27 atribut (lisensi CC BY-SA 4.0).
- **Alur Pemrosesan:** Data Acquisition → Exploration → Cleaning → Feature Engineering → Training → Evaluasi → Deployment.
- **Algoritma:** Logistic Regression dan Random Forest dibandingkan terhadap baseline Dummy Classifier.
            """
        )
        st.caption("Sumber dataset: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")

    with st.container(border=True):
        st.markdown('<div class="card-header-title">⚠️ Batasan Model &amp; Data</div>', unsafe_allow_html=True)
        st.markdown(
            """
- Data bersifat *self-reported* dari survei OSMI (2014–2016) sehingga belum tentu mewakili seluruh populasi pekerja teknologi saat ini.
- Ukuran sampel relatif kecil sehingga metrik evaluasi dapat sedikit bervariasi pada pembagian data yang berbeda.
- Hubungan antar-variabel bersifat korelasional pada data survei, bukan hubungan sebab-akibat maupun diagnosis medis.
            """
        )