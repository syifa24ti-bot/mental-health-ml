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
    initial_sidebar_state="expanded",
)

# ---------- GAYA: PINK & HIJAU LEMBUT, MODERN ----------
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        :root {
            --pink: #db2777;
            --pink-dark: #be185d;
            --pink-soft: #fdf2f8;
            --pink-line: #fbcfe8;
            --green: #059669;
            --green-dark: #065f46;
            --green-soft: #ecfdf5;
            --green-line: #a7f3d0;
            --ink: #1f2937;
            --muted: #6b7280;
            --line: #e5e7eb;
        }

        /* ---------- Dasar ---------- */
        .stApp {
            background:
                radial-gradient(circle at 8% 0%, #ffe4f0 0%, transparent 42%),
                radial-gradient(circle at 100% 20%, #fbcfe8 0%, transparent 40%),
                linear-gradient(180deg, #fde7f1 0%, #fdeef5 55%, #fce4ef 100%);
            background-attachment: fixed;
        }
        header[data-testid="stHeader"] { background: transparent; }
        .stApp, .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3,
        .stApp h4, .stApp button, .stApp input, .stApp li, .stApp caption,
        .stApp [data-testid="stCaptionContainer"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        .block-container {
            padding-top: 3rem;
            padding-bottom: 5rem;
            max-width: 1100px;
        }
        /* jarak antar elemen lebih lega */
        div[data-testid="stVerticalBlock"] { gap: 1.15rem; }
        div[data-testid="stHorizontalBlock"] { row-gap: 1.2rem; }
        footer, #MainMenu { visibility: hidden; }

        /* ---------- Hero / Header ---------- */
        .hero {
            position: relative;
            overflow: hidden;
            background: linear-gradient(120deg, #ffffff 0%, #fdf2f8 55%, #ecfdf5 100%);
            border: 1px solid var(--pink-line);
            border-radius: 20px;
            padding: 2.1rem 2.3rem;
            margin-bottom: 1.6rem;
            box-shadow: 0 14px 36px -16px rgba(219, 39, 119, 0.40);
        }
        .hero::after {
            content: "";
            position: absolute;
            right: -60px; top: -60px;
            width: 220px; height: 220px;
            background: radial-gradient(circle, rgba(5,150,105,0.16), transparent 70%);
            border-radius: 50%;
        }
        .hero-row { display: flex; align-items: center; gap: 1.6rem; position: relative; z-index: 1; }
        .hero-icon {
            flex: 0 0 auto;
            width: 78px; height: 78px;
            display: flex; align-items: center; justify-content: center;
            background: linear-gradient(135deg, #db2777, #f472b6);
            border-radius: 22px;
            box-shadow: 0 12px 24px -8px rgba(219, 39, 119, 0.6);
        }
        .hero-icon svg { width: 40px; height: 40px; }
        .hero-title { margin-bottom: 0.9rem !important; }
        .hero-chips { gap: 0.55rem !important; }
        .hero-kicker {
            display: inline-block;
            background: var(--green-soft);
            color: var(--green-dark);
            border: 1px solid var(--green-line);
            border-radius: 999px;
            padding: 0.12rem 0.7rem;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            margin-bottom: 0.35rem;
        }
        .hero-title {
            font-size: 1.65rem;
            line-height: 1.25;
            font-weight: 800;
            color: var(--ink);
            margin: 0 0 0.55rem 0;
            padding: 0;
        }
        .hero-chips { display: flex; flex-wrap: wrap; gap: 0.4rem; }
        .chip {
            background: rgba(255,255,255,0.85);
            border: 1px solid var(--line);
            color: #4b5563;
            border-radius: 999px;
            padding: 0.18rem 0.7rem;
            font-size: 0.76rem;
            font-weight: 500;
        }

        /* ---------- Expander ---------- */
        div[data-testid="stExpander"] {
            background: #ffffff;
            border: 1px solid var(--line) !important;
            border-radius: 14px !important;
            box-shadow: 0 2px 8px -4px rgba(0,0,0,0.08);
        }
        div[data-testid="stExpander"] summary { font-weight: 600; color: var(--ink); }

        /* ---------- Tab ---------- */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.4rem;
            background: #ffffff;
            padding: 0.45rem;
            margin-bottom: 0.6rem;
            border-radius: 16px;
            border: 1px solid var(--pink-line);
            box-shadow: 0 2px 8px -4px rgba(0,0,0,0.08);
        }
        .stTabs [data-baseweb="tab"] {
            height: 2.5rem;
            border-radius: 10px;
            padding: 0 1.1rem;
            font-weight: 600;
            color: var(--muted);
            background: transparent;
        }
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #fdf2f8, #fce7f3);
            color: var(--pink-dark) !important;
        }
        .stTabs [data-baseweb="tab-highlight"],
        .stTabs [data-baseweb="tab-border"] { display: none; }

        /* ---------- Stepper ---------- */
        .stepper {
            display: flex;
            align-items: flex-start;
            margin: 2rem 0 1.6rem 0;
        }
        .step { flex: 1; display: flex; flex-direction: column; align-items: center; position: relative; text-align: center; }
        .step::after {
            content: "";
            position: absolute;
            top: 19px; left: 50%;
            width: 100%; height: 3px;
            background: var(--line);
            z-index: 0;
        }
        .step:last-child::after { display: none; }
        .step.done::after { background: linear-gradient(90deg, #34d399, #34d399); }
        .dot {
            position: relative; z-index: 1;
            width: 40px; height: 40px;
            border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            font-weight: 800; font-size: 0.95rem;
            background: #ffffff;
            color: var(--muted);
            border: 2px solid var(--line);
            transition: all 0.25s ease;
        }
        .step.active .dot {
            background: var(--pink);
            border-color: var(--pink);
            color: #ffffff;
            box-shadow: 0 0 0 6px rgba(219, 39, 119, 0.15);
        }
        .step.done .dot {
            background: var(--green);
            border-color: var(--green);
            color: #ffffff;
        }
        .step-label { margin-top: 0.45rem; font-size: 0.8rem; font-weight: 600; color: var(--muted); }
        .step.active .step-label { color: var(--pink-dark); }
        .step.done .step-label { color: var(--green-dark); }

        /* ---------- Kartu (container border) ---------- */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: #ffffff !important;
            border: 1px solid var(--line) !important;
            border-radius: 18px !important;
            padding: 1.9rem 2.1rem !important;
            margin-bottom: 1.4rem;
            box-shadow: 0 10px 28px -14px rgba(190, 24, 93, 0.30);
            transition: box-shadow 0.25s ease, border-color 0.25s ease;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: var(--pink-line) !important;
            box-shadow: 0 10px 28px -12px rgba(219, 39, 119, 0.25);
        }
        .part-title {
            display: flex; align-items: center; gap: 0.5rem;
            font-size: 1.02rem;
            font-weight: 800;
            color: var(--pink-dark);
            margin: 0 0 0.2rem 0;
        }
        .part-title::before {
            content: "";
            width: 5px; height: 1.1rem;
            border-radius: 4px;
            background: linear-gradient(180deg, #db2777, #f472b6);
        }
        .part-title.green { color: var(--green-dark); }
        .part-title.green::before { background: linear-gradient(180deg, #059669, #34d399); }
        .part-sub { font-size: 0.85rem; color: var(--muted); margin: 0 0 1.2rem 0.85rem; }

        /* ---------- Input ---------- */
        .stApp label p { font-size: 0.84rem !important; font-weight: 600 !important; color: #374151; }
        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] {
            border-radius: 10px !important;
            border-color: var(--line) !important;
            background-color: #fcfcfd !important;
        }
        div[data-baseweb="select"] > div:hover,
        div[data-baseweb="input"]:hover { border-color: #f472b6 !important; }
        div[data-baseweb="select"] > div:focus-within,
        div[data-baseweb="input"]:focus-within {
            border-color: var(--pink) !important;
            box-shadow: 0 0 0 3px rgba(219, 39, 119, 0.14) !important;
        }

        /* ---------- Tombol ---------- */
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 700 !important;
            padding: 0.55rem 1rem !important;
            border: 1px solid var(--line) !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease !important;
        }
        .stButton > button:hover { transform: translateY(-2px); border-color: #f472b6 !important; color: var(--pink-dark) !important; }
        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #db2777, #ec4899) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 8px 18px -8px rgba(219, 39, 119, 0.65);
        }
        .stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #be185d, #db2777) !important;
            color: #ffffff !important;
            box-shadow: 0 12px 22px -8px rgba(219, 39, 119, 0.75);
        }

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #fff5fa 0%, #fbd5e8 100%);
            border-right: 1px solid var(--pink-line);
        }
        section[data-testid="stSidebar"] > div { padding: 1.2rem 0.6rem; }
        section[data-testid="stSidebar"] h3 { color: var(--pink-dark); font-weight: 800; }

        /* ---------- Metric ---------- */
        div[data-testid="stMetric"] {
            background: linear-gradient(135deg, #ffffff, #f0fdf4);
            border: 1px solid var(--green-line);
            border-radius: 14px;
            padding: 0.8rem 1rem;
        }
        div[data-testid="stMetricValue"] { color: var(--green-dark); font-weight: 800; }

        /* ---------- Hasil prediksi ---------- */
        .result-panel {
            display: flex;
            align-items: center;
            gap: 1.6rem;
            border-radius: 20px;
            padding: 1.9rem 2.1rem;
            margin-top: 1.4rem;
            border: 1px solid;
            box-shadow: 0 12px 30px -16px rgba(17, 24, 39, 0.35);
            animation: pop 0.4s ease;
        }
        @keyframes pop { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
        .result-yes { background: linear-gradient(135deg, #fdf2f8, #ffffff); border-color: var(--pink-line); }
        .result-no  { background: linear-gradient(135deg, #ecfdf5, #ffffff); border-color: var(--green-line); }
        .ring {
            flex: 0 0 auto;
            width: 132px; height: 132px;
            border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
        }
        .ring-in {
            width: 98px; height: 98px;
            border-radius: 50%;
            background: #ffffff;
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            box-shadow: inset 0 0 0 1px var(--line);
        }
        .ring-in b { font-size: 1.55rem; font-weight: 800; color: var(--ink); line-height: 1.1; }
        .ring-in span { font-size: 0.68rem; font-weight: 700; color: var(--muted); letter-spacing: 0.04em; }
        .result-body { flex: 1; min-width: 0; }
        .result-tag { font-size: 0.72rem; font-weight: 800; letter-spacing: 0.06em; margin-bottom: 0.25rem; }
        .result-title { font-size: 1.3rem; font-weight: 800; color: var(--ink); line-height: 1.3; margin-bottom: 0.8rem; }
        .prob-row { display: flex; gap: 0.6rem; flex-wrap: wrap; }
        .prob-box {
            flex: 1; min-width: 130px;
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 12px;
            padding: 0.55rem 0.85rem;
        }
        .prob-box .k { font-size: 0.72rem; color: var(--muted); font-weight: 600; }
        .prob-box .v { font-size: 1.2rem; font-weight: 800; }
        .note-soft {
            margin-top: 0.7rem;
            font-size: 0.8rem;
            color: #92400e;
            background: #fffbeb;
            border: 1px solid #fde68a;
            border-radius: 10px;
            padding: 0.45rem 0.75rem;
        }
        @media (max-width: 700px) {
            .result-panel { flex-direction: column; text-align: center; }
            .hero-row { flex-direction: column; align-items: flex-start; }
            .step-label { font-size: 0.68rem; }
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


@st.cache_resource(show_spinner="Melatih model dari data survei...")
def load_bundle():
    return pl.build_bundle()


bundle = load_bundle()
clean = bundle["clean"]


def default_val(col, fallback):
    modes = clean[col].mode()
    return modes[0] if len(modes) > 0 else fallback


# ---------- STATE ----------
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


# ---------- HEADER ----------
st.markdown(
    """
    <div class="hero">
        <div class="hero-row">
            <div class="hero-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 21s-7-4.4-9.3-9.1C1.1 8.5 3 5 6.4 5c2 0 3.6 1.1 4.4 2.6l1.2 2 1.2-2C14 6.1 15.600 5 17.600 5 21 5 22.900 8.500 21.300 11.900 19 16.600 12 21 12 21z"/>
                    <path d="M3.500 12.500h4l1.800-3 2.600 6 1.800-3h6.800" stroke-width="1.5"/>
                </svg>
            </div>
            <div>
                <span class="hero-kicker">OSMI Tech Survey</span>
                <h1 class="hero-title">Prediksi Kecenderungan Mencari<br>Perawatan Kesehatan Mental</h1>
                <div class="hero-chips">
                    <span class="chip">Pekerja industri teknologi</span>
                    <span class="chip">Syifa Nasywa Azzahra</span>
                    <span class="chip">2455301186</span>
                    <span class="chip">3 TI E</span>
                    <span class="chip">Politeknik Caltex Riau</span>
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander(":material/info: Catatan: Bukan alat diagnosis", expanded=False):
    st.write(
        "Aplikasi pembelajaran machine learning ini menggambarkan pola pada data survei. "
        "Hasilnya tidak boleh digunakan untuk menilai kondisi atau mengambil keputusan terhadap individu."
    )

# ---------- SIDEBAR ----------
with st.sidebar:
    st.subheader(":material/tune: Pengaturan")
    model_name = st.radio(
        "Model yang digunakan",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression adalah model terbaik pada evaluasi (F1-Score tertinggi).",
    )
    if st.button(":material/restart_alt: Reset isian", use_container_width=True):
        st.session_state.wizard_step = 1
        st.session_state.pred_result = None
        st.rerun()
    st.divider()
    st.caption(
        "Model dilatih ulang dari data survei saat aplikasi dibuka, dengan langkah yang sama seperti "
        "pada notebook (cleaning, encoding, split 80:20, scaling)."
    )

# ---------- TAB UTAMA ----------
tab1, tab2, tab3 = st.tabs([
    ":material/psychology: Prediksi",
    ":material/monitoring: Performa model",
    ":material/menu_book: Tentang proyek",
])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    fi = st.session_state.form_inputs
    step = st.session_state.wizard_step

    def step_html(n, label):
        if step == n:
            cls, mark = "step active", str(n)
        elif step > n:
            cls, mark = "step done", "✓"
        else:
            cls, mark = "step", str(n)
        return f'<div class="{cls}"><div class="dot">{mark}</div><div class="step-label">{label}</div></div>'

    st.markdown(
        f"""
        <div class="stepper">
            {step_html(1, "Profil &amp; Riwayat")}
            {step_html(2, "Lingkungan &amp; Dukungan")}
            {step_html(3, "Keterbukaan &amp; Hasil")}
        </div>
        """,
        unsafe_allow_html=True,
    )

    yn_opts = ["No", "Yes"]
    ynd_opts = ["Yes", "No", "Don't know"]
    ymn_opts = ["Yes", "No", "Maybe"]
    ysn_opts = ["Yes", "No", "Some of them"]

    if step == 1:
        with st.container(border=True):
            st.markdown('<div class="part-title">Profil Responden</div>', unsafe_allow_html=True)
            st.markdown('<div class="part-sub">Data diri singkat sebagai titik awal.</div>', unsafe_allow_html=True)
            g_opts = ["Male", "Female", "Other"]
            cg_opts = ["United States", "United Kingdom", "Canada", "Germany", "Other"]
            wi_opts = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]

            c1, c2, c3 = st.columns(3, gap="large")
            fi["Age"] = c1.number_input(
                "Usia (tahun)",
                min_value=18,
                max_value=80,
                value=int(fi["Age"]) if 18 <= int(fi["Age"]) <= 80 else 30,
            )
            fi["Gender"] = c2.selectbox("Gender", g_opts, index=safe_index(g_opts, fi["Gender"]), format_func=tr)
            fi["Country_group"] = c3.selectbox("Negara", cg_opts, index=safe_index(cg_opts, fi["Country_group"]), format_func=tr)

        with st.container(border=True):
            st.markdown('<div class="part-title green">Riwayat &amp; Kondisi</div>', unsafe_allow_html=True)
            st.markdown('<div class="part-sub">Riwayat keluarga dan pengalaman di tempat kerja.</div>', unsafe_allow_html=True)
            r1, r2, r3 = st.columns(3, gap="large")
            fi["family_history"] = r1.selectbox(
                "Ada riwayat kesehatan mental di keluarga?",
                yn_opts,
                index=safe_index(yn_opts, fi["family_history"]),
                format_func=tr,
            )
            fi["work_interfere"] = r2.selectbox(
                "Seberapa sering masalah kesehatan mental mengganggu pekerjaan?",
                wi_opts,
                index=safe_index(wi_opts, fi["work_interfere"]),
                format_func=tr,
                help="Ini fitur yang paling berpengaruh pada model (lihat tab Performa model).",
            )
            fi["obs_consequence"] = r3.selectbox(
                "Pernah melihat dampak negatif terkait kesehatan mental di tempat kerja?",
                yn_opts,
                index=safe_index(yn_opts, fi["obs_consequence"]),
                format_func=tr,
            )

        _, next_c = st.columns([3, 1])
        if next_c.button("Lanjut", icon=":material/arrow_forward:", type="primary", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()

    elif step == 2:
        with st.container(border=True):
            st.markdown('<div class="part-title green">Lingkungan &amp; Dukungan Perusahaan</div>', unsafe_allow_html=True)
            st.markdown('<div class="part-sub">Gambaran tempat kerja dan fasilitas yang tersedia.</div>', unsafe_allow_html=True)
            emp_opts = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
            co_opts = ["Yes", "No", "Not sure"]
            lv_opts = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]

            e1, e2, e3 = st.columns(3, gap="large")
            fi["no_employees"] = e1.selectbox("Jumlah karyawan perusahaan", emp_opts, index=safe_index(emp_opts, fi["no_employees"]), format_func=tr)
            fi["self_employed"] = e2.selectbox("Bekerja mandiri (self-employed)?", yn_opts, index=safe_index(yn_opts, fi["self_employed"]), format_func=tr)
            fi["remote_work"] = e3.selectbox("Bekerja jarak jauh (remote)?", yn_opts, index=safe_index(yn_opts, fi["remote_work"]), format_func=tr)

            e4, e5, e6 = st.columns(3, gap="large")
            fi["tech_company"] = e4.selectbox("Perusahaan bergerak di bidang teknologi?", yn_opts, index=safe_index(yn_opts, fi["tech_company"]), format_func=tr)
            fi["benefits"] = e5.selectbox("Ada manfaat kesehatan mental?", ynd_opts, index=safe_index(ynd_opts, fi["benefits"]), format_func=tr)
            fi["care_options"] = e6.selectbox("Tahu pilihan perawatan yang tersedia?", co_opts, index=safe_index(co_opts, fi["care_options"]), format_func=tr)

            e7, e8, e9 = st.columns(3, gap="large")
            fi["wellness_program"] = e7.selectbox("Ada program wellness?", ynd_opts, index=safe_index(ynd_opts, fi["wellness_program"]), format_func=tr)
            fi["seek_help"] = e8.selectbox("Ada informasi sumber bantuan?", ynd_opts, index=safe_index(ynd_opts, fi["seek_help"]), format_func=tr)
            fi["anonymity"] = e9.selectbox("Anonimitas terjaga saat memakai layanan?", ynd_opts, index=safe_index(ynd_opts, fi["anonymity"]), format_func=tr)

            fi["leave"] = st.selectbox("Kemudahan cuti untuk kesehatan mental", lv_opts, index=safe_index(lv_opts, fi["leave"]), format_func=tr)

        back_c, _, next_c = st.columns([1, 2, 1])
        if back_c.button("Kembali", icon=":material/arrow_back:", use_container_width=True):
            st.session_state.wizard_step = 1
            st.rerun()
        if next_c.button("Lanjut", icon=":material/arrow_forward:", type="primary", use_container_width=True):
            st.session_state.wizard_step = 3
            st.rerun()

    else:
        with st.container(border=True):
            st.markdown('<div class="part-title">Pandangan tentang Keterbukaan</div>', unsafe_allow_html=True)
            st.markdown('<div class="part-sub">Seberapa terbuka responden membicarakan kesehatan.</div>', unsafe_allow_html=True)
            mvp_opts = ["Yes", "No", "Don't know"]

            o1, o2, o3 = st.columns(3, gap="large")
            fi["mental_health_consequence"] = o1.selectbox("Membicarakan kesehatan mental berdampak negatif?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_consequence"]), format_func=tr)
            fi["phys_health_consequence"] = o2.selectbox("Membicarakan kesehatan fisik berdampak negatif?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_consequence"]), format_func=tr)
            fi["coworkers"] = o3.selectbox("Mau membicarakan dengan rekan kerja?", ysn_opts, index=safe_index(ysn_opts, fi["coworkers"]), format_func=tr)

            o4, o5, o6 = st.columns(3, gap="large")
            fi["supervisor"] = o4.selectbox("Mau membicarakan dengan atasan?", ysn_opts, index=safe_index(ysn_opts, fi["supervisor"]), format_func=tr)
            fi["mental_health_interview"] = o5.selectbox("Mau membahas kesehatan mental saat wawancara kerja?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_interview"]), format_func=tr)
            fi["phys_health_interview"] = o6.selectbox("Mau membahas kesehatan fisik saat wawancara kerja?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_interview"]), format_func=tr)

            fi["mental_vs_physical"] = st.selectbox(
                "Perusahaan memperlakukan kesehatan mental sama pentingnya dengan kesehatan fisik?",
                mvp_opts,
                index=safe_index(mvp_opts, fi["mental_vs_physical"]),
                format_func=tr,
            )

        back_c, _, pred_c = st.columns([1, 1.4, 1.6])
        if back_c.button("Kembali", icon=":material/arrow_back:", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()
        if pred_c.button("Prediksi", icon=":material/auto_awesome:", type="primary", use_container_width=True):
            proba, contrib = pl.predict_one(bundle, model_name, dict(fi))
            st.session_state.pred_result = {
                "proba": float(proba),
                "contrib": contrib,
                "model_name": model_name,
            }

        if st.session_state.pred_result is not None:
            res = st.session_state.pred_result
            proba = res["proba"]
            contrib = res["contrib"]
            used_model = res["model_name"]
            is_yes = proba >= 0.5

            p_cls = "result-yes" if is_yes else "result-no"
            t_col = "#9d174d" if is_yes else "#065f46"
            ring_col = "#db2777" if is_yes else "#059669"
            shown = proba if is_yes else 1 - proba
            shown_lbl = "YES" if is_yes else "NO"
            kesimpulan = (
                "Cenderung PERNAH mencari perawatan (Yes)"
                if is_yes
                else "Cenderung BELUM pernah mencari perawatan (No)"
            )
            near_line = ""
            if 0.4 <= proba <= 0.6:
                near_line = (
                    '<div class="note-soft">Peluangnya dekat dengan batas 50%, '
                    "jadi hasil ini kurang pasti.</div>"
                )

            st.markdown(
                f"""
                <div class="result-panel {p_cls}">
                    <div class="ring" style="background: conic-gradient({ring_col} {shown * 100:.1f}%, #e5e7eb 0);">
                        <div class="ring-in">
                            <b>{shown * 100:.0f}%</b>
                            <span>{shown_lbl}</span>
                        </div>
                    </div>
                    <div class="result-body">
                        <div class="result-tag" style="color:{t_col};">HASIL PREDIKSI · {used_model.upper()}</div>
                        <div class="result-title">{kesimpulan}</div>
                        <div class="prob-row">
                            <div class="prob-box">
                                <div class="k">Peluang kelas Yes</div>
                                <div class="v" style="color:#be185d;">{proba * 100:.1f}%</div>
                            </div>
                            <div class="prob-box">
                                <div class="k">Peluang kelas No</div>
                                <div class="v" style="color:#065f46;">{(1 - proba) * 100:.1f}%</div>
                            </div>
                        </div>
                        {near_line}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.caption("Ini adalah perkiraan berdasarkan pola pada data survei, bukan diagnosis.")

            if contrib is not None:
                with st.expander(":material/insights: Faktor yang paling memengaruhi hasil ini (Logistic Regression)"):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(top, color="#db2777")
                    st.caption(
                        "Nilai positif mendorong hasil ke Yes, nilai negatif mendorong ke No. "
                        "Nama kolom adalah fitur hasil one-hot encoding, misalnya work_interfere_Often."
                    )

# ==================== TAB 2: PERFORMA MODEL ====================
with tab2:
    st.write("")
    with st.container(border=True):
        st.markdown('<div class="part-title">Ringkasan Data &amp; Evaluasi Model</div>', unsafe_allow_html=True)
        st.markdown('<div class="part-sub">Jumlah data dan perbandingan hasil tiap model.</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3, gap="large")
        c1.metric("Data latih", f"{bundle['shape']['train'][0]:,}")
        c2.metric("Data uji", f"{bundle['shape']['test'][0]:,}")
        c3.metric("Fitur", f"{bundle['shape']['train'][1]:,}")
        st.write("")
        st.dataframe(bundle["metrics"].round(4), use_container_width=True)

    with st.container(border=True):
        st.markdown('<div class="part-title green">Confusion Matrix</div>', unsafe_allow_html=True)
        st.markdown('<div class="part-sub">Baris = aktual, kolom = prediksi.</div>', unsafe_allow_html=True)
        cols = st.columns(3, gap="large")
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

    with st.expander(":material/science: Eksperimen tanpa fitur `work_interfere` & fitur paling berpengaruh"):
        cmp = pd.DataFrame({
            "Accuracy dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
            "Accuracy tanpa WI": bundle["no_wi"]["Accuracy"],
            "F1 dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
            "F1 tanpa WI": bundle["no_wi"]["F1-Score"],
        }).round(4)
        st.dataframe(cmp, use_container_width=True)
        st.caption(
            "Tanpa work_interfere, performa turun cukup besar. Sebagian besar kemampuan prediksi "
            "bersumber dari fitur tersebut, sehingga hasil terbaik perlu ditafsirkan dengan hati-hati."
        )

        st.divider()
        a, b = st.columns(2, gap="large")
        coef = bundle["coef"]
        with a:
            st.caption("Logistic Regression · koefisien terbesar")
            st.bar_chart(coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(), color="#db2777")
        with b:
            st.caption("Random Forest · feature importance")
            st.bar_chart(bundle["imp"].sort_values(ascending=False).head(10).sort_values(), color="#059669")

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    st.write("")
    with st.container(border=True):
        st.markdown('<div class="part-title">Tentang Proyek</div>', unsafe_allow_html=True)
        st.markdown('<div class="part-sub">Tujuan, data, dan alur kerja.</div>', unsafe_allow_html=True)
        st.markdown(
            """
            - **Tujuan:** Memprediksi kecenderungan pekerja industri teknologi mencari perawatan kesehatan mental (`treatment`: Yes / No).
            - **Data:** Mental Health in Tech Survey dari Open Sourcing Mental Illness (OSMI), tersedia di Kaggle (1.259 responden, 27 atribut, lisensi CC BY-SA 4.0).
            - **Alur:** Data Acquisition → Data Exploration → Data Cleaning → Transformation dan Feature Engineering → Training → Prediksi → Evaluasi → Deployment.
            - **Model:** Logistic Regression dan Random Forest, dibandingkan dengan baseline (Dummy Classifier).
            """
        )
        st.caption("Sumber data: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")

    with st.container(border=True):
        st.markdown('<div class="part-title green">Keterbatasan</div>', unsafe_allow_html=True)
        st.markdown('<div class="part-sub">Hal yang perlu diingat saat membaca hasil.</div>', unsafe_allow_html=True)
        st.markdown(
            """
            - Data bersifat *self-reported*, berasal dari survei OSMI (pengisian 2014 sampai awal 2016), dan responden belum tentu mewakili seluruh pekerja industri teknologi.
            - Jumlah data relatif kecil sehingga angka evaluasi dapat berubah pada pembagian data yang berbeda.
            - Hubungan antar-atribut tidak dapat dianggap sebagai hubungan sebab-akibat.
            - Hasil model **bukan diagnosis** dan tidak digunakan untuk memberi label atau mengambil keputusan yang merugikan individu.
            """
        )