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

# ---------- gaya visual: Modern Rose & Emerald Glassmorphism ----------
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        @keyframes fadeSlideUp {
            from {
                opacity: 0;
                transform: translateY(12px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes pulseGlow {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.45; }
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #1e293b;
        }

        /* Latar belakang halaman dengan gradien lembut */
        .stApp {
            background: radial-gradient(circle at 12% 8%, #fff1f5 0%, #fcfbf9 42%, #f0fdf8 100%);
        }

        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 4rem;
            max-width: 1120px;
            animation: fadeSlideUp 0.45s cubic-bezier(0.16, 1, 0.3, 1);
        }

        /* Hero Banner */
        .app-hero {
            position: relative;
            overflow: hidden;
            background: linear-gradient(135deg, #ffffff 0%, #fff5f8 50%, #ecfdf5 100%);
            border: 1px solid rgba(244, 114, 182, 0.28);
            border-radius: 24px;
            padding: 1.85rem 2.1rem;
            margin-bottom: 1.15rem;
            box-shadow: 0 12px 32px -8px rgba(15, 23, 42, 0.06), 0 4px 12px -2px rgba(236, 72, 153, 0.05);
        }

        .app-hero::before {
            content: "";
            position: absolute;
            top: -40%;
            right: -8%;
            width: 320px;
            height: 320px;
            background: radial-gradient(circle, rgba(16, 185, 129, 0.14) 0%, transparent 70%);
            border-radius: 50%;
            pointer-events: none;
        }

        .badge-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-bottom: 0.85rem;
        }

        .pill-rose {
            background: linear-gradient(135deg, #fce7f3 0%, #fbcfe8 100%);
            color: #9d174d;
            border: 1px solid #f9a8d4;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            padding: 0.28rem 0.85rem;
            border-radius: 999px;
        }

        .pill-mint {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
            color: #166534;
            border: 1px solid #86efac;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            padding: 0.28rem 0.85rem;
            border-radius: 999px;
        }

        .live-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background-color: #16a34a;
            animation: pulseGlow 2s infinite;
        }

        .app-hero h1 {
            font-size: 1.75rem;
            font-weight: 800;
            background: linear-gradient(120deg, #0f172a 25%, #be185d 70%, #059669 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.025em;
            line-height: 1.25;
            margin: 0 0 0.5rem 0;
        }

        .hero-meta {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.86rem;
            color: #475569;
            font-weight: 500;
        }

        .hero-chip {
            background: rgba(255, 255, 255, 0.78);
            border: 1px solid #e2e8f0;
            padding: 0.2rem 0.65rem;
            border-radius: 8px;
            font-size: 0.8rem;
            color: #334155;
        }

        /* Stepper / Progress Bar */
        .stepper-card {
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(8px);
            border: 1px solid #e2e8f0;
            border-radius: 20px;
            padding: 1.15rem 1.4rem;
            margin-bottom: 1.15rem;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.03);
            animation: fadeSlideUp 0.35s ease-out;
        }

        .stepper-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 0.75rem;
        }

        .stepper-title {
            font-size: 0.96rem;
            font-weight: 700;
            color: #0f172a;
        }

        .stepper-sub {
            font-size: 0.81rem;
            color: #64748b;
        }

        .step-badge-count {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            color: #334155;
        }

        .step-track {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.75rem;
        }

        .step-pill {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            padding: 0.65rem 0.95rem;
            border-radius: 14px;
            font-size: 0.84rem;
            font-weight: 600;
            border: 1.5px solid #e2e8f0;
            background: #f8fafc;
            color: #64748b;
            transition: all 0.25s ease;
        }

        .step-num {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 22px;
            height: 22px;
            border-radius: 50%;
            font-size: 0.75rem;
            font-weight: 700;
            background: #e2e8f0;
            color: #475569;
        }

        .step-pill.active-pink {
            background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 100%);
            border-color: #f472b6;
            color: #9d174d;
            box-shadow: 0 4px 12px rgba(236, 72, 153, 0.1);
        }

        .step-pill.active-pink .step-num {
            background: #db2777;
            color: #ffffff;
        }

        .step-pill.active-green {
            background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
            border-color: #34d399;
            color: #065f46;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.1);
        }

        .step-pill.active-green .step-num {
            background: #059669;
            color: #ffffff;
        }

        .step-pill.done {
            background: #ecfdf5;
            border-color: #6ee7b7;
            color: #047857;
        }

        .step-pill.done .step-num {
            background: #10b981;
            color: #ffffff;
        }

        /* Section Group Heading */
        .group-heading {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.98rem;
            font-weight: 700;
            color: #0f172a;
            margin: 0.15rem 0 0.95rem 0;
            padding: 0.35rem 0.85rem;
            border-radius: 10px;
            background: linear-gradient(90deg, #fdf2f8 0%, transparent 100%);
            border-left: 4px solid #ec4899;
        }

        .group-heading.green-accent {
            background: linear-gradient(90deg, #ecfdf5 0%, transparent 100%);
            border-left-color: #10b981;
        }

        /* Card & Input Styling */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: rgba(255, 255, 255, 0.95) !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 20px !important;
            padding: 0.5rem 0.65rem;
            box-shadow: 0 4px 20px -4px rgba(15, 23, 42, 0.04);
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
            animation: fadeSlideUp 0.35s ease-out;
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: #f9a8d4 !important;
            box-shadow: 0 10px 26px -6px rgba(236, 72, 153, 0.09);
        }

        label, .stSelectbox label, .stNumberInput label {
            color: #334155 !important;
            font-weight: 600 !important;
            font-size: 0.85rem !important;
        }

        /* Metric Card Polish */
        div[data-testid="stMetric"] {
            background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 0.85rem 1rem;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        div[data-testid="stMetric"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(15, 23, 42, 0.06);
        }

        div[data-testid="stMetricValue"] {
            font-weight: 800 !important;
            color: #0f172a !important;
        }

        /* Result Banner Card */
        .result-banner-yes {
            background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
            border: 1.5px solid #34d399;
            border-radius: 16px;
            padding: 1.15rem 1.35rem;
            margin-top: 0.75rem;
            color: #064e3b;
        }

        .result-banner-no {
            background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 100%);
            border: 1.5px solid #f472b6;
            border-radius: 16px;
            padding: 1.15rem 1.35rem;
            margin-top: 0.75rem;
            color: #831843;
        }

        .result-title {
            font-size: 1.05rem;
            font-weight: 800;
            margin-bottom: 0.25rem;
        }

        .result-sub {
            font-size: 0.84rem;
            opacity: 0.9;
        }

        /* Tombol */
        .stButton > button {
            border-radius: 14px !important;
            font-weight: 700 !important;
            padding: 0.62rem 1.15rem !important;
            border: 1px solid #cbd5e1 !important;
            transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 18px rgba(15, 23, 42, 0.09);
            border-color: #f472b6 !important;
        }

        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #ec4899 0%, #db2777 50%, #be185d 100%) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 6px 16px rgba(219, 39, 119, 0.25) !important;
        }

        .stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #db2777 0%, #be185d 60%, #9d174d 100%) !important;
            box-shadow: 0 10px 22px rgba(219, 39, 119, 0.34) !important;
        }

        /* Tab Utama */
        div[data-testid="stTabs"] button[role="tab"] {
            font-weight: 700 !important;
            font-size: 0.92rem !important;
            color: #64748b !important;
            padding: 0.65rem 1.1rem !important;
            border-radius: 12px 12px 0 0 !important;
            transition: color 0.2s ease, background-color 0.2s ease;
        }

        div[data-testid="stTabs"] button[role="tab"]:hover {
            background-color: rgba(253, 242, 248, 0.6) !important;
            color: #be185d !important;
        }

        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
            color: #be185d !important;
            border-bottom: 3px solid #db2777 !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #f8faf9 0%, #fdf8fa 100%) !important;
            border-right: 1px solid #e2e8f0 !important;
        }

        .sidebar-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 0.95rem 1rem;
            margin-bottom: 0.85rem;
            box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
        }

        .sidebar-card-title {
            font-size: 0.85rem;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 0.35rem;
        }

        .sidebar-card-text {
            font-size: 0.78rem;
            color: #64748b;
            line-height: 1.5;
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
            <span class="pill-rose">📊 OSMI Tech Survey</span>
            <span class="pill-mint"><span class="live-dot"></span> Model Siap Digunakan</span>
        </div>
        <h1>🧠 Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental</h1>
        <div class="hero-meta">
            <span>Pekerja Industri Teknologi</span>
            <span class="hero-chip">👩‍💻 Syifa Nasywa Azzahra</span>
            <span class="hero-chip">🆔 2455301186</span>
            <span class="hero-chip">🎓 3 TI E · Politeknik Caltex Riau</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("⚠️ Catatan Penting: Bukan Alat Diagnosis Medis", expanded=False):
    st.write(
        "Aplikasi ini merupakan proyek pembelajaran machine learning untuk membaca pola pada data survei. "
        "Hasil prediksi tidak boleh dijadikan diagnosis klinis maupun dasar keputusan terhadap individu."
    )

# ---------- sidebar ----------
with st.sidebar:
    st.markdown("### ⚙️ Pengaturan Model")
    model_name = st.radio(
        "Pilih algoritma klasifikasi",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression memiliki F1-Score tertinggi pada data uji.",
    )
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="sidebar-card">
            <div class="sidebar-card-title">🔄 Alur Pelatihan Otomatis</div>
            <div class="sidebar-card-text">
                Model dilatih ulang dari data survei saat aplikasi dibuka menggunakan alur pemrosesan yang sama
                (pembersihan, encoding, pembagian data 80:20, dan scaling).
            </div>
        </div>
        <div class="sidebar-card">
            <div class="sidebar-card-title">💡 Tips Penggunaan</div>
            <div class="sidebar-card-text">
                Lengkapi <b>Langkah 1</b> dan <b>Langkah 2</b> pada tab Prediksi, lalu klik tombol prediksi untuk melihat peluang serta faktor dominan.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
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
    s1_icon = "1" if step == 1 else "✓"
    s2_cls = "active-green" if step == 2 else ""

    st.markdown(
        f"""
        <div class="stepper-card">
            <div class="stepper-top">
                <div>
                    <div class="stepper-title">📝 Alur Pengisian Data Responden</div>
                    <div class="stepper-sub">Dipisah menjadi 2 langkah singkat agar nyaman diisi dan tidak menumpuk di satu layar.</div>
                </div>
                <div class="step-badge-count">Langkah <strong>{step}</strong> dari <strong>2</strong></div>
            </div>
            <div class="step-track">
                <div class="step-pill {s1_cls}">
                    <span class="step-num">{s1_icon}</span>
                    <span>Profil &amp; Riwayat Utama</span>
                </div>
                <div class="step-pill {s2_cls}">
                    <span class="step-num">2</span>
                    <span>Lingkungan Kerja &amp; Keterbukaan</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if step == 1:
        with st.container(border=True):
            st.markdown('<div class="group-heading">👤 Profil Responden</div>', unsafe_allow_html=True)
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
            st.markdown('<div class="group-heading green-accent">🩺 Riwayat &amp; Dampak di Tempat Kerja</div>', unsafe_allow_html=True)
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
        _, btn_col = st.columns([2.2, 1])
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
                st.markdown('<div class="group-heading green-accent">🏢 Lingkungan Kerja &amp; Kebijakan</div>', unsafe_allow_html=True)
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
                st.markdown('<div class="group-heading">💬 Keterbukaan &amp; Persepsi Sosial</div>', unsafe_allow_html=True)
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
        is_yes = proba >= 0.5
        label = (
            "✅ Cenderung PERNAH mencari perawatan (Yes)"
            if is_yes
            else "ℹ️ Cenderung BELUM pernah mencari perawatan (No)"
        )
        banner_cls = "result-banner-yes" if is_yes else "result-banner-no"

        st.markdown("<br>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">🎯 Hasil Prediksi</div>', unsafe_allow_html=True)
            m1, m2 = st.columns(2, gap="medium")
            m1.metric("Peluang Kelas Yes", f"{proba * 100:.1f}%")
            m2.metric("Peluang Kelas No", f"{(1 - proba) * 100:.1f}%")
            st.progress(proba)

            st.markdown(
                f"""
                <div class="{banner_cls}">
                    <div class="result-title">{label}</div>
                    <div class="result-sub">Algoritma: <b>{used_model}</b> · Perkiraan berdasarkan pola data survei, bukan diagnosis medis.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if contrib is not None:
                st.markdown("<br>", unsafe_allow_html=True)
                with st.expander("📊 Lihat faktor paling berpengaruh pada prediksi ini", expanded=True):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(top, color="#ec4899")
                    st.caption("Nilai positif mendorong ke kelas Yes; nilai negatif mendorong ke kelas No.")

# ==================== TAB 2: PERFORMA MODEL ====================
with tab2:
    sub_p1, sub_p2 = st.tabs([
        "📈 Metrik & Confusion Matrix",
        "🔍 Fitur & Eksperimen WI",
    ])

    with sub_p1:
        with st.container(border=True):
            st.markdown('<div class="group-heading">📈 Ringkasan Data &amp; Evaluasi Model</div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3, gap="medium")
            c1.metric("Data Latih", f"{bundle['shape']['train'][0]:,}")
            c2.metric("Data Uji", f"{bundle['shape']['test'][0]:,}")
            c3.metric("Jumlah Fitur", f"{bundle['shape']['train'][1]:,}")
            st.markdown("<br>", unsafe_allow_html=True)
            st.dataframe(bundle["metrics"].round(4), use_container_width=True)

        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">🧮 Confusion Matrix (Baris = Aktual, Kolom = Prediksi)</div>', unsafe_allow_html=True)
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
            st.markdown('<div class="group-heading">🧪 Eksperimen Tanpa Fitur `work_interfere`</div>', unsafe_allow_html=True)
            cmp = pd.DataFrame({
                "Accuracy (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
                "Accuracy (Tanpa WI)": bundle["no_wi"]["Accuracy"],
                "F1-Score (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
                "F1-Score (Tanpa WI)": bundle["no_wi"]["F1-Score"],
            }).round(4)
            st.dataframe(cmp, use_container_width=True)
            st.caption("Tanpa `work_interfere`, performa turun cukup signifikan.")

        with st.container(border=True):
            st.markdown('<div class="group-heading green-accent">🏆 10 Fitur Paling Berpengaruh</div>', unsafe_allow_html=True)
            a, b = st.columns(2, gap="medium")
            coef = bundle["coef"]
            with a:
                st.caption("**Logistic Regression** (koefisien)")
                st.bar_chart(
                    coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(),
                    color="#db2777",
                )
            with b:
                st.caption("**Random Forest** (feature importance)")
                st.bar_chart(
                    bundle["imp"].sort_values(ascending=False).head(10).sort_values(),
                    color="#10b981",
                )

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    t_info, t_limit = st.tabs(["📌 Informasi Proyek", "⚠️ Keterbatasan"])
    with t_info:
        with st.container(border=True):
            st.markdown('<div class="group-heading">📌 Tentang Proyek</div>', unsafe_allow_html=True)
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
            st.markdown('<div class="group-heading green-accent">⚠️ Keterbatasan Model &amp; Data</div>', unsafe_allow_html=True)
            st.markdown(
                """
- Data bersifat *self-reported* dari survei OSMI (2014–awal 2016) dan belum tentu mewakili seluruh pekerja teknologi.
- Ukuran dataset relatif kecil sehingga nilai metrik dapat bergeser pada pembagian data yang berbeda.
- Hubungan antar-fitur bersifat asosiatif pada data survei, bukan hubungan sebab-akibat maupun diagnosis medis.
                """
            )