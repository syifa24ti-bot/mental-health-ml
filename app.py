"""
app.py - Aplikasi Streamlit
Klasifikasi Kecenderungan Mencari Perawatan Kesehatan Mental pada Pekerja Industri Teknologi
Syifa Nasywa Azzahra | 2455301186 | 3 TI E | Politeknik Caltex Riau
"""
import pandas as pd
import streamlit as st

import pipeline as pl

st.set_page_config(
    page_title="Kesehatan Mental Pekerja Teknologi",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- GAYA: TENANG, JELAS, MUDAH DIBACA ----------
st.markdown(
    """
    <style>
        :root {
            --teal: #176b65;
            --teal-dark: #145b56;
            --teal-soft: #eaf3ef;
            --teal-line: #c8ddd3;
            --pink: #b84a70;
            --pink-dark: #9e3f63;
            --pink-soft: #fbecf1;
            --pink-line: #e9c0cf;
            --green: #34745c;
            --green-dark: #285d49;
            --green-soft: #edf5ef;
            --green-line: #c8ddd0;
            --ink: #203631;
            --muted: #50635d;
            --line: #d3e1da;
        }

        /* ---------- Dasar ---------- */
        .stApp {
            background:
                radial-gradient(ellipse at 8% 2%, rgba(232, 183, 199, 0.64) 0%, transparent 37%),
                radial-gradient(ellipse at 96% 25%, rgba(188, 219, 196, 0.72) 0%, transparent 40%),
                radial-gradient(ellipse at 66% 100%, rgba(239, 205, 217, 0.48) 0%, transparent 48%),
                linear-gradient(135deg, #f6edf1 0%, #eef5ef 54%, #f6edf1 100%);
            background-attachment: fixed;
        }
        header[data-testid="stHeader"] { background: transparent; }
        .stApp, .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3,
        .stApp h4, .stApp button, .stApp input, .stApp li, .stApp caption,
        .stApp [data-testid="stCaptionContainer"] {
            font-family: sans-serif;
        }
        .block-container {
            max-width: 1080px;
        }
        footer, #MainMenu { visibility: hidden; }

        /* ---------- Hero / Header ---------- */
        .hero {
            position: relative;
            overflow: hidden;
            background:
                radial-gradient(circle at 92% 10%, rgba(188, 219, 196, 0.75) 0%, transparent 36%),
                linear-gradient(115deg, #fff1f6 0%, #f9edf2 48%, #eaf5ee 100%);
            border: 1px solid #e6cbd5;
            border-radius: 24px;
            padding: 2rem 2.25rem;
            margin-bottom: 1.4rem;
            box-shadow: 0 14px 32px -20px rgba(184, 74, 112, 0.32), 0 12px 28px -24px rgba(52, 116, 92, 0.45);
        }
        .hero::after {
            content: "";
            position: absolute;
            right: -60px; top: -60px;
            width: 220px; height: 220px;
            background: radial-gradient(circle, rgba(52,116,92,0.25), transparent 70%);
            border-radius: 50%;
        }
        .hero::before {
            content: "";
            position: absolute;
            left: 34%;
            bottom: -115px;
            width: 220px;
            height: 220px;
            background: radial-gradient(circle, rgba(232, 183, 199, 0.42), transparent 72%);
            border-radius: 50%;
        }
        .hero-row { display: flex; align-items: center; gap: 1.5rem; position: relative; z-index: 1; }
        .hero-icon {
            flex: 0 0 auto;
            width: 76px; height: 76px;
            display: flex; align-items: center; justify-content: center;
            background: linear-gradient(135deg, #a84266, #b84a70);
            border-radius: 24px;
            box-shadow: 0 10px 22px -10px rgba(23, 107, 101, 0.65);
        }
        .hero-icon svg { width: 40px; height: 40px; }
        .hero-title { margin-bottom: 0.55rem !important; }
        .hero-chips { gap: 0.5rem !important; }
        .hero-kicker {
            display: inline-block;
            background: var(--green-soft);
            color: var(--green-dark);
            border: 1px solid var(--green-line);
            border-radius: 999px;
            padding: 0.25rem 0.8rem;
            font-size: 0.88rem;
            font-weight: 700;
            margin-bottom: 0.55rem;
        }
        .hero-title {
            font-size: 2rem;
            line-height: 1.2;
            font-weight: 800;
            color: var(--ink);
            margin: 0 0 0.5rem 0;
            padding: 0;
        }
        .hero-description {
            color: var(--muted);
            font-size: 1.05rem;
            line-height: 1.55;
            margin: 0 0 0.85rem;
        }
        .hero-chips { display: flex; flex-wrap: wrap; gap: 0.4rem; }
        .chip {
            background: rgba(255,255,255,0.92);
            border: 1px solid #ead3dc;
            color: var(--ink);
            border-radius: 999px;
            padding: 0.3rem 0.8rem;
            font-size: 0.9rem;
            font-weight: 600;
        }

        /* ---------- Expander ---------- */
        div[data-testid="stExpander"] {
            background: linear-gradient(120deg, #fff8fb 0%, #f2f7f3 100%);
            border: 1px solid var(--line) !important;
            border-radius: 16px !important;
            box-shadow: 0 2px 8px -4px rgba(0,0,0,0.08);
        }
        div[data-testid="stExpander"] summary { font-size: 1rem; font-weight: 700; color: var(--ink); }

        /* ---------- Tab ---------- */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            background: linear-gradient(120deg, #fff7fa 0%, #f1f7f2 100%);
            padding: 0.5rem;
            margin-bottom: 0.8rem;
            border-radius: 18px;
            border: 1px solid #e6cbd5;
            box-shadow: 0 2px 8px -4px rgba(0,0,0,0.08);
        }
        .stTabs [data-baseweb="tab"] {
            min-height: 3rem;
            border-radius: 12px;
            padding: 0 1.2rem;
            font-size: 1rem;
            font-weight: 700;
            color: var(--muted);
            background: transparent;
        }
        .stTabs [aria-selected="true"] {
            background: var(--pink-soft);
            color: var(--pink-dark) !important;
        }
        .stTabs [data-baseweb="tab-highlight"],
        .stTabs [data-baseweb="tab-border"] { display: none; }

        /* ---------- Kartu (container border) ---------- */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: linear-gradient(135deg, #fff8fb 0%, #f1f7f2 100%) !important;
            border: 1px solid #e5d4dc !important;
            border-radius: 20px !important;
            padding: 1.5rem 1.7rem !important;
            margin-bottom: 1rem;
            box-shadow: 0 10px 24px -18px rgba(184, 74, 112, 0.3), 0 8px 20px -18px rgba(52, 116, 92, 0.4);
        }
        .section-note {
            color: var(--muted);
            font-size: 1rem;
            line-height: 1.5;
            margin-top: -0.55rem;
            margin-bottom: 0.8rem;
        }

        /* ---------- Input ---------- */
        .stApp label p { font-size: 1rem !important; font-weight: 650 !important; color: #29413b; line-height: 1.45; }
        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] {
            min-height: 3.1rem;
            border-radius: 13px !important;
            border-color: var(--line) !important;
            background-color: #fffafd !important;
        }
        div[data-baseweb="select"] > div:hover,
        div[data-baseweb="input"]:hover { border-color: #d686a0 !important; }
        div[data-baseweb="select"] > div:focus-within,
        div[data-baseweb="input"]:focus-within {
            border-color: var(--pink) !important;
            box-shadow: 0 0 0 3px rgba(184, 74, 112, 0.18) !important;
        }

        /* ---------- Tombol ---------- */
        .stButton > button {
            min-height: 3.1rem;
            border-radius: 14px !important;
            font-weight: 700 !important;
            padding: 0.65rem 1.15rem !important;
            font-size: 1rem !important;
            border: 1px solid var(--line) !important;
        }
        .stButton > button:hover { border-color: var(--pink-line) !important; color: var(--pink-dark) !important; }
        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #b84a70, #a84266) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 8px 18px -10px rgba(184, 74, 112, 0.55);
        }
        .stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #a84266, #963957) !important;
            color: #ffffff !important;
        }

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"] {
            background: linear-gradient(160deg, #f8edf2 0%, #eff6f0 68%, #e9f2eb 100%);
            border-right: 1px solid var(--teal-line);
        }
        section[data-testid="stSidebar"] > div { padding: 1.2rem 0.6rem; }
        section[data-testid="stSidebar"] h3 { color: var(--teal-dark); font-weight: 800; }

        /* ---------- Metric ---------- */
        div[data-testid="stMetric"] {
            background: linear-gradient(135deg, #fff5f8 0%, #edf6ef 100%);
            border: 1px solid var(--green-line);
            border-radius: 16px;
            padding: 1rem 1.1rem;
        }
        div[data-testid="stMetricValue"] { color: var(--green-dark); font-weight: 800; }

        /* ---------- Hasil prediksi ---------- */
        .result-panel {
            display: flex;
            align-items: center;
            gap: 1.6rem;
            border-radius: 22px;
            padding: 1.7rem 1.9rem;
            margin-top: 1.2rem;
            border: 1px solid;
            box-shadow: 0 12px 30px -20px rgba(32, 54, 49, 0.38);
            animation: pop 0.4s ease;
        }
        @keyframes pop { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
        .result-yes { background: linear-gradient(135deg, #edf5ef, #ffffff); border-color: var(--green-line); }
        .result-no  { background: linear-gradient(135deg, #edf4f2, #ffffff); border-color: var(--teal-line); }
        .ring {
            flex: 0 0 auto;
            width: 138px; height: 138px;
            border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
        }
        .ring-in {
            width: 104px; height: 104px;
            border-radius: 50%;
            background: #ffffff;
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            box-shadow: inset 0 0 0 1px var(--line);
        }
        .ring-in b { font-size: 1.65rem; font-weight: 800; color: var(--ink); line-height: 1.1; }
        .ring-in span { font-size: 0.85rem; font-weight: 700; color: var(--muted); }
        .result-body { flex: 1; min-width: 0; }
        .result-tag { font-size: 0.9rem; font-weight: 800; margin-bottom: 0.35rem; }
        .result-title { font-size: 1.4rem; font-weight: 800; color: var(--ink); line-height: 1.4; margin-bottom: 0.8rem; }
        .prob-row { display: flex; gap: 0.6rem; flex-wrap: wrap; }
        .prob-box {
            flex: 1; min-width: 130px;
            background: #ffffff;
            border: 1px solid var(--line);
            border-radius: 14px;
            padding: 0.7rem 0.9rem;
        }
        .prob-box .k { font-size: 0.95rem; color: var(--muted); font-weight: 600; }
        .prob-box .v { font-size: 1.3rem; font-weight: 800; }
        .note-soft {
            margin-top: 0.7rem;
            font-size: 0.95rem;
            color: #694b16;
            background: #fbf6e8;
            border: 1px solid #e8d8a8;
            border-radius: 12px;
            padding: 0.6rem 0.8rem;
        }
        @media (max-width: 700px) {
            .result-panel { flex-direction: column; text-align: center; }
            .hero-row { flex-direction: column; align-items: flex-start; }
            .hero-title { font-size: 1.6rem; }
            div[data-testid="stVerticalBlockBorderWrapper"] { padding: 1.2rem !important; }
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
    "United States": "Amerika Serikat", "United Kingdom": "Britania Raya",
    "Canada": "Kanada", "Germany": "Jerman",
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
                <svg viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                    <path d="M12 21s-7-4.4-9.3-9.1C1.1 8.5 3 5 6.4 5c2 0 3.6 1.1 4.4 2.6l1.2 2 1.2-2C14 6.1 15.600 5 17.600 5 21 5 22.900 8.500 21.300 11.900 19 16.600 12 21 12 21z"/>
                    <path d="M3.500 12.500h4l1.800-3 2.600 6 1.800-3h6.800" stroke-width="1.5"/>
                </svg>
            </div>
            <div>
                <span class="hero-kicker">Kesehatan mental pekerja industri teknologi</span>
                <h1 class="hero-title">Kecenderungan mencari perawatan</h1>
                <p class="hero-description">Gambaran pola berdasarkan pengalaman dan dukungan di tempat kerja.</p>
                <div class="hero-chips">
                    <span class="chip">3 langkah mudah</span>
                    <span class="chip">Data survei OSMI</span>
                    <span class="chip">Tidak ada jawaban benar atau salah</span>
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info(
    "Hasil hanya untuk pembelajaran, bukan diagnosis atau saran medis. "
    "Jawaban Anda tidak menentukan nilai atau kondisi diri Anda.",
    icon=":material/info:",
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
    if st.button(":material/restart_alt: Kembali ke langkah awal", width="stretch"):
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
    ":material/psychology: Isi pertanyaan",
    ":material/monitoring: Hasil dan evaluasi",
    ":material/menu_book: Tentang aplikasi",
])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    fi = st.session_state.form_inputs
    step = st.session_state.wizard_step

    step_labels = {
        1: "Profil dan riwayat",
        2: "Lingkungan dan dukungan",
        3: "Pandangan dan hasil",
    }
    st.progress(step / 3, text=f"Langkah {step} dari 3 · {step_labels[step]}")

    yn_opts = ["No", "Yes"]
    ynd_opts = ["Yes", "No", "Don't know"]
    ymn_opts = ["Yes", "No", "Maybe"]
    ysn_opts = ["Yes", "No", "Some of them"]

    if step == 1:
        with st.container(border=True):
            st.subheader("Profil singkat", icon=":material/person:")
            st.markdown('<p class="section-note">Informasi dasar untuk memahami konteks jawaban.</p>', unsafe_allow_html=True)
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
            fi["Gender"] = c2.selectbox("Jenis kelamin", g_opts, index=safe_index(g_opts, fi["Gender"]), format_func=tr)
            fi["Country_group"] = st.selectbox(
                "Negara tempat tinggal",
                cg_opts,
                index=safe_index(cg_opts, fi["Country_group"]),
                format_func=tr,
            )

        with st.container(border=True):
            st.subheader("Riwayat dan pengalaman", icon=":material/history:")
            st.markdown('<p class="section-note">Ceritakan pengalaman yang berkaitan dengan kesehatan mental.</p>', unsafe_allow_html=True)
            r1, r2 = st.columns(2, gap="large")
            fi["family_history"] = r1.selectbox(
                "Ada riwayat kesehatan mental di keluarga?",
                yn_opts,
                index=safe_index(yn_opts, fi["family_history"]),
                format_func=tr,
            )
            fi["work_interfere"] = r2.selectbox(
                "Seberapa sering kesehatan mental mengganggu pekerjaan?",
                wi_opts,
                index=safe_index(wi_opts, fi["work_interfere"]),
                format_func=tr,
                help="Pilih seberapa sering kondisi kesehatan mental memengaruhi pekerjaan Anda.",
            )
            fi["obs_consequence"] = st.selectbox(
                "Pernah melihat dampak negatif terkait kesehatan mental di tempat kerja?",
                yn_opts,
                index=safe_index(yn_opts, fi["obs_consequence"]),
                format_func=tr,
            )

        _, next_c = st.columns([3, 1])
        if next_c.button("Lanjut", icon=":material/arrow_forward:", type="primary", width="stretch"):
            st.session_state.wizard_step = 2
            st.rerun()

    elif step == 2:
        with st.container(border=True):
            st.subheader("Lingkungan dan dukungan kerja", icon=":material/work:")
            st.markdown('<p class="section-note">Informasi tentang tempat kerja dan dukungan yang tersedia.</p>', unsafe_allow_html=True)
            emp_opts = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
            co_opts = ["Yes", "No", "Not sure"]
            lv_opts = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]

            e1, e2 = st.columns(2, gap="large")
            fi["no_employees"] = e1.selectbox("Jumlah karyawan di perusahaan", emp_opts, index=safe_index(emp_opts, fi["no_employees"]), format_func=tr)
            fi["self_employed"] = e2.selectbox("Apakah Anda bekerja sendiri?", yn_opts, index=safe_index(yn_opts, fi["self_employed"]), format_func=tr)

            e3, e4 = st.columns(2, gap="large")
            fi["remote_work"] = e3.selectbox("Apakah Anda bekerja dari rumah?", yn_opts, index=safe_index(yn_opts, fi["remote_work"]), format_func=tr)
            fi["tech_company"] = e4.selectbox("Apakah perusahaan bergerak di bidang teknologi?", yn_opts, index=safe_index(yn_opts, fi["tech_company"]), format_func=tr)

            e5, e6 = st.columns(2, gap="large")
            fi["benefits"] = e5.selectbox("Ada fasilitas kesehatan mental?", ynd_opts, index=safe_index(ynd_opts, fi["benefits"]), format_func=tr)
            fi["care_options"] = e6.selectbox("Apakah Anda tahu pilihan layanan yang tersedia?", co_opts, index=safe_index(co_opts, fi["care_options"]), format_func=tr)

            e7, e8 = st.columns(2, gap="large")
            fi["wellness_program"] = e7.selectbox("Ada program kesejahteraan mental?", ynd_opts, index=safe_index(ynd_opts, fi["wellness_program"]), format_func=tr)
            fi["seek_help"] = e8.selectbox("Ada informasi tempat meminta bantuan?", ynd_opts, index=safe_index(ynd_opts, fi["seek_help"]), format_func=tr)
            fi["anonymity"] = st.selectbox("Apakah privasi Anda dijaga saat menggunakan layanan?", ynd_opts, index=safe_index(ynd_opts, fi["anonymity"]), format_func=tr)

            fi["leave"] = st.selectbox("Seberapa mudah mengambil cuti untuk kesehatan mental?", lv_opts, index=safe_index(lv_opts, fi["leave"]), format_func=tr)

        back_c, _, next_c = st.columns([1, 2, 1])
        if back_c.button("Kembali", icon=":material/arrow_back:", width="stretch"):
            st.session_state.wizard_step = 1
            st.rerun()
        if next_c.button("Lanjut", icon=":material/arrow_forward:", type="primary", width="stretch"):
            st.session_state.wizard_step = 3
            st.rerun()

    else:
        with st.container(border=True):
            st.subheader("Pandangan tentang keterbukaan", icon=":material/forum:")
            st.markdown('<p class="section-note">Pilih jawaban yang paling sesuai dengan pandangan Anda.</p>', unsafe_allow_html=True)
            mvp_opts = ["Yes", "No", "Don't know"]

            o1, o2 = st.columns(2, gap="large")
            fi["mental_health_consequence"] = o1.selectbox("Membicarakan kesehatan mental berdampak negatif?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_consequence"]), format_func=tr)
            fi["phys_health_consequence"] = o2.selectbox("Membicarakan kesehatan fisik berdampak negatif?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_consequence"]), format_func=tr)

            o3, o4 = st.columns(2, gap="large")
            fi["coworkers"] = o3.selectbox("Mau membicarakan hal ini dengan rekan kerja?", ysn_opts, index=safe_index(ysn_opts, fi["coworkers"]), format_func=tr)
            fi["supervisor"] = o4.selectbox("Mau membicarakan hal ini dengan atasan?", ysn_opts, index=safe_index(ysn_opts, fi["supervisor"]), format_func=tr)

            o5, o6 = st.columns(2, gap="large")
            fi["mental_health_interview"] = o5.selectbox("Membahas kesehatan mental saat wawancara kerja?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_interview"]), format_func=tr)
            fi["phys_health_interview"] = o6.selectbox("Membahas kesehatan fisik saat wawancara kerja?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_interview"]), format_func=tr)

            fi["mental_vs_physical"] = st.selectbox(
                "Apakah kesehatan mental sama pentingnya dengan kesehatan fisik di tempat kerja?",
                mvp_opts,
                index=safe_index(mvp_opts, fi["mental_vs_physical"]),
                format_func=tr,
            )

        back_c, _, pred_c = st.columns([1, 1.4, 1.6])
        if back_c.button("Kembali", icon=":material/arrow_back:", width="stretch"):
            st.session_state.wizard_step = 2
            st.rerun()
        if pred_c.button("Lihat perkiraan", icon=":material/insights:", type="primary", width="stretch"):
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
            t_col = "#285d49" if is_yes else "#145b56"
            ring_col = "#34745c" if is_yes else "#176b65"
            shown = proba if is_yes else 1 - proba
            shown_lbl = "YA" if is_yes else "TIDAK"
            kesimpulan = (
                "Model memperkirakan Anda cenderung pernah mencari perawatan"
                if is_yes
                else "Model memperkirakan Anda cenderung belum pernah mencari perawatan"
            )
            near_line = ""
            if 0.4 <= proba <= 0.6:
                near_line = (
                    '<div class="note-soft">Perkiraan ini dekat dengan batas 50%, '
                    "sehingga hasilnya kurang pasti.</div>"
                )

            st.subheader("Hasil perkiraan", icon=":material/insights:")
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
                                <div class="k">Peluang pernah mencari perawatan</div>
                                <div class="v" style="color:#285d49;">{proba * 100:.1f}%</div>
                            </div>
                            <div class="prob-box">
                                <div class="k">Peluang belum pernah mencari perawatan</div>
                                <div class="v" style="color:#145b56;">{(1 - proba) * 100:.1f}%</div>
                            </div>
                        </div>{near_line}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.caption("Ini adalah perkiraan berdasarkan pola pada data survei, bukan diagnosis.")

            if contrib is not None:
                with st.expander(":material/insights: Lihat faktor yang memengaruhi hasil"):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(
                        top,
                        color="#34745c",
                        alt="Delapan faktor dengan kontribusi terbesar terhadap perkiraan model",
                    )
                    st.caption(
                        "Batang ke kanan mendukung perkiraan pernah mencari perawatan, sedangkan "
                        "batang ke kiri mendukung perkiraan sebaliknya. Ini adalah hubungan dalam model, "
                        "bukan bukti sebab-akibat."
                    )

# ==================== TAB 2: PERFORMA MODEL ====================
with tab2:
    st.subheader("Hasil dan evaluasi model", icon=":material/monitoring:")
    with st.container(border=True):
        st.subheader("Ringkasan data dan evaluasi")
        st.markdown('<p class="section-note">Jumlah data yang digunakan dan perbandingan hasil model.</p>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3, gap="large")
        c1.metric("Data latih", f"{bundle['shape']['train'][0]:,}")
        c2.metric("Data uji", f"{bundle['shape']['test'][0]:,}")
        c3.metric("Fitur", f"{bundle['shape']['train'][1]:,}")
        st.write("")
        st.dataframe(
            bundle["metrics"].round(4),
            width="stretch",
            alt="Perbandingan nilai evaluasi untuk setiap model",
        )

    with st.container(border=True):
        st.subheader("Perbandingan hasil prediksi", icon=":material/table_chart:")
        st.markdown('<p class="section-note">Tabel menunjukkan jawaban sebenarnya dan hasil yang diperkirakan model.</p>', unsafe_allow_html=True)
        cols = st.columns(3, gap="large")
        for col, (name, cm) in zip(cols, bundle["cms"].items()):
            with col:
                st.markdown(f"**{name}**")
                st.dataframe(
                    pd.DataFrame(
                        cm,
                        index=["Aktual Tidak", "Aktual Ya"],
                        columns=["Prediksi Tidak", "Prediksi Ya"],
                    ),
                    width="stretch",
                    alt=f"Perbandingan hasil aktual dan prediksi untuk {name}",
                )

    with st.expander(":material/science: Lihat analisis tambahan"):
        cmp = pd.DataFrame({
            "Accuracy dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
            "Accuracy tanpa WI": bundle["no_wi"]["Accuracy"],
            "F1 dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
            "F1 tanpa WI": bundle["no_wi"]["F1-Score"],
        }).round(4)
        st.dataframe(
            cmp,
            width="stretch",
            alt="Perbandingan evaluasi model dengan dan tanpa informasi tentang dampak pada pekerjaan",
        )
        st.caption(
            "Hasil berubah cukup besar ketika informasi tentang dampak pada pekerjaan tidak digunakan. "
            "Karena itu, hasil model perlu ditafsirkan dengan hati-hati."
        )

        a, b = st.columns(2, gap="large")
        coef = bundle["coef"]
        with a:
            st.markdown("**Faktor pada Logistic Regression**")
            st.bar_chart(
                coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(),
                color="#34745c",
                alt="Sepuluh faktor dengan pengaruh terbesar pada model Logistic Regression",
            )
        with b:
            st.markdown("**Faktor pada Random Forest**")
            st.bar_chart(
                bundle["imp"].sort_values(ascending=False).head(10).sort_values(),
                color="#176b65",
                alt="Sepuluh faktor yang paling berpengaruh pada model Random Forest",
            )

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    st.subheader("Tentang aplikasi", icon=":material/menu_book:")
    with st.container(border=True):
        st.subheader("Tujuan dan sumber data")
        st.markdown('<p class="section-note">Informasi singkat tentang cara kerja perkiraan ini.</p>', unsafe_allow_html=True)
        st.markdown(
            """
            - **Tujuan:** Memprediksi kecenderungan pekerja industri teknologi mencari perawatan kesehatan mental (`treatment`: Yes / No).
            - **Data:** Mental Health in Tech Survey dari Open Sourcing Mental Illness (OSMI), tersedia di Kaggle (1.259 responden, 27 atribut, lisensi CC BY-SA 4.0).
            - **Alur:** Data Acquisition → Data Exploration → Data Cleaning → Transformation dan Feature Engineering → Training → Prediksi → Evaluasi → Deployment.
            - **Model:** Logistic Regression dan Random Forest, dibandingkan dengan baseline (Dummy Classifier).
            """
        )
        st.caption("Proyek oleh Syifa Nasywa Azzahra · Politeknik Caltex Riau")
        st.caption("Sumber data: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")

    with st.container(border=True):
        st.subheader("Hal yang perlu diingat", icon=":material/priority_high:")
        st.markdown('<p class="section-note">Perkiraan memiliki batasan dan tidak menggantikan bantuan profesional.</p>', unsafe_allow_html=True)
        st.markdown(
            """
            - Data bersifat *self-reported*, berasal dari survei OSMI (pengisian 2014 sampai awal 2016), dan responden belum tentu mewakili seluruh pekerja industri teknologi.
            - Jumlah data relatif kecil sehingga angka evaluasi dapat berubah pada pembagian data yang berbeda.
            - Hubungan antar-atribut tidak dapat dianggap sebagai hubungan sebab-akibat.
            - Hasil model **bukan diagnosis** dan tidak digunakan untuk memberi label atau mengambil keputusan yang merugikan individu.
            """
        )