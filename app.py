
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Green Jobs Indonesia 2030",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
:root {
    --green-dark: #064E2F;
    --green-main: #12824C;
    --green-soft: #E8F6EA;
    --blue-main: #0A66A8;
    --blue-soft: #E9F4FF;
    --yellow-main: #F0B429;
    --yellow-soft: #FFF5D6;
    --cream: #FFFDF5;
    --ink: #133124;
    --muted: #4D6258;
    --red-main: #C94A3A;
    --red-soft: #FFF0EE;
}

.stApp {
    background:
      radial-gradient(circle at top left, rgba(190,231,196,0.65), transparent 35%),
      radial-gradient(circle at top right, rgba(233,244,255,0.75), transparent 30%),
      linear-gradient(180deg, #F7FBF4 0%, #FFFDF5 50%, #F2FAF3 100%);
    color: var(--ink);
}

html, body, [class*="css"] {
    font-family: Inter, Segoe UI, Arial, sans-serif;
}

h1, h2, h3, h4, h5, h6, p, span, div, label {
    color: inherit;
}

.block-container {
    padding-top: 1.35rem;
    padding-bottom: 3rem;
    max-width: 1280px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #063926 0%, #0B5A3D 100%);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stRadio"] div[role="radiogroup"] > label {
    background: rgba(255,255,255,0.08);
    border-radius: 13px;
    padding: 8px 10px;
    margin-bottom: 6px;
    transition: all .25s ease;
}

[data-testid="stRadio"] div[role="radiogroup"] > label:hover {
    background: rgba(255,255,255,0.18);
    transform: translateX(4px);
}

.hero {
    position: relative;
    overflow: hidden;
    background:
        linear-gradient(135deg, rgba(6,78,47,0.98), rgba(18,130,76,0.95)),
        radial-gradient(circle at 85% 20%, rgba(240,180,41,0.35), transparent 25%);
    border-radius: 28px;
    padding: 34px;
    color: white !important;
    box-shadow: 0 18px 45px rgba(6,78,47,0.22);
    margin-bottom: 24px;
    animation: fadeInUp .65s ease both;
}

.hero:after {
    content: "🌱";
    position: absolute;
    right: 34px;
    bottom: -18px;
    font-size: 132px;
    opacity: 0.16;
    transform: rotate(-10deg);
}

.hero h1 {
    color: white !important;
    font-size: clamp(34px, 5vw, 64px);
    line-height: 1;
    font-weight: 900;
    margin: 0 0 10px 0;
    letter-spacing: -1.2px;
}

.hero p {
    color: rgba(255,255,255,0.95) !important;
    font-size: 18px;
    max-width: 820px;
    margin: 0;
}

.badge-row {
    margin-top: 18px;
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

.badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 8px 13px;
    border-radius: 999px;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.25);
    color: white !important;
    font-weight: 800;
    font-size: 13px;
}

.section-title {
    color: var(--green-dark) !important;
    font-size: 28px;
    font-weight: 900;
    margin: 12px 0 12px 0;
    letter-spacing: -0.4px;
}

.subtle {
    color: var(--muted) !important;
    font-size: 15px;
}

.metric-card, .info-card, .sector-card, .source-card {
    background: rgba(255,255,255,0.96);
    border-radius: 22px;
    padding: 20px;
    box-shadow: 0 10px 28px rgba(18, 72, 45, 0.08);
    border: 1px solid rgba(18,130,76,0.14);
    color: var(--ink) !important;
    transition: transform .22s ease, box-shadow .22s ease, border .22s ease;
    animation: fadeInUp .45s ease both;
}

.metric-card:hover, .info-card:hover, .sector-card:hover, .source-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 18px 38px rgba(18, 72, 45, 0.14);
    border-color: rgba(18,130,76,0.35);
}

.metric-icon {
    font-size: 30px;
    margin-bottom: 8px;
}

.metric-label {
    color: var(--muted) !important;
    font-size: 13px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .5px;
    margin-bottom: 6px;
}

.metric-value {
    color: var(--green-dark) !important;
    font-size: 33px;
    font-weight: 900;
    line-height: 1.08;
}

.metric-note {
    color: var(--muted) !important;
    font-size: 13px;
    margin-top: 8px;
    line-height: 1.4;
}

.info-card h3, .sector-card h3, .source-card h3 {
    color: var(--green-dark) !important;
    margin-top: 0;
    font-size: 19px;
    font-weight: 900;
}

.info-card p, .sector-card p, .source-card p {
    color: var(--ink) !important;
    font-size: 15px;
    line-height: 1.55;
}

.highlight-card {
    background: linear-gradient(135deg, #FFF8DE, #FFFFFF);
    border-left: 8px solid var(--yellow-main);
}

.blue-card {
    background: linear-gradient(135deg, #E9F4FF, #FFFFFF);
    border-left: 8px solid var(--blue-main);
}

.green-card {
    background: linear-gradient(135deg, #E8F6EA, #FFFFFF);
    border-left: 8px solid var(--green-main);
}

.warning-card {
    background: linear-gradient(135deg, #FFF0EE, #FFFFFF);
    border-left: 8px solid var(--red-main);
}

.status-badge {
    display: inline-block;
    padding: 8px 12px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 900;
    margin-bottom: 8px;
}

.status-high { background: #DFF7E5; color: #064E2F !important; }
.status-mid { background: #E9F4FF; color: #0A4A7A !important; }
.status-dev { background: #FFF5D6; color: #815A00 !important; }
.status-low { background: #FFF0EE; color: #8D2F24 !important; }

.progress-wrap {
    background: #E7EFEA;
    border-radius: 999px;
    height: 15px;
    overflow: hidden;
    margin: 12px 0 4px 0;
}

.progress-bar {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #12824C, #F0B429);
    animation: growWidth 1s ease-out both;
}

.progress-label {
    color: var(--muted) !important;
    font-size: 13px;
    font-weight: 800;
}

.rank-card {
    background: white;
    border: 1px solid rgba(18,130,76,0.15);
    border-radius: 18px;
    padding: 14px 16px;
    margin-bottom: 10px;
    box-shadow: 0 8px 20px rgba(18,72,45,0.07);
    transition: all .2s ease;
}

.rank-card:hover {
    transform: translateX(4px);
    box-shadow: 0 14px 28px rgba(18,72,45,0.11);
}

.rank-card b {
    color: var(--green-dark) !important;
    font-size: 16px;
}

.rank-card span {
    color: var(--muted) !important;
    font-size: 13px;
}

.timeline {
    display: flex;
    flex-direction: column;
    gap: 13px;
}

.timeline-item {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    background: white;
    border: 1px solid rgba(18,130,76,0.12);
    border-radius: 16px;
    padding: 14px;
    transition: all .2s ease;
}

.timeline-item:hover {
    transform: translateX(4px);
    box-shadow: 0 8px 20px rgba(18,72,45,0.08);
}

.timeline-dot {
    min-width: 34px;
    height: 34px;
    border-radius: 50%;
    background: var(--green-main);
    color: white !important;
    display: grid;
    place-items: center;
    font-weight: 900;
}

.timeline-text {
    color: var(--ink) !important;
    line-height: 1.45;
}

.timeline-text b {
    color: var(--green-dark) !important;
}

/* Tabs: forced visible in light/dark mode */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
}

.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.95) !important;
    border-radius: 999px !important;
    padding: 8px 18px !important;
    border: 1px solid rgba(18,130,76,0.22) !important;
    color: var(--green-dark) !important;
    opacity: 1 !important;
}

.stTabs [data-baseweb="tab"] p {
    color: var(--green-dark) !important;
    font-weight: 900 !important;
}

.stTabs [aria-selected="true"] {
    background: #DFF7E5 !important;
    color: var(--green-dark) !important;
    border-color: #7ACB91 !important;
    box-shadow: 0 8px 18px rgba(18,72,45,0.08);
}

.stTabs [aria-selected="true"] p {
    color: var(--green-dark) !important;
    font-weight: 900 !important;
}

.stSelectbox label, .stMultiSelect label, .stSlider label {
    color: var(--green-dark) !important;
    font-weight: 900 !important;
}

div[data-testid="stDataFrame"] {
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 10px 28px rgba(18,72,45,0.08);
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes growWidth {
    from { width: 0; }
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return (
        pd.read_csv("data_kpi.csv"),
        pd.read_csv("data_ebt.csv"),
        pd.read_csv("data_sektor.csv"),
        pd.read_csv("data_green_jobs.csv"),
        pd.read_csv("data_wilayah.csv"),
        pd.read_csv("data_skills.csv"),
        pd.read_csv("data_sources.csv"),
    )

kpi, ebt, sektor, jobs, wilayah, skills, sources = load_data()

GREEN_DARK = "#064E2F"
INK = "#133124"
MUTED = "#4D6258"
GREEN = "#12824C"
GREEN_LIGHT = "#8CCB74"
BLUE = "#0A66A8"
YELLOW = "#F0B429"
ORANGE = "#E8862F"
RED = "#C94A3A"
GRID = "rgba(18,130,76,0.14)"
PALETTE = [GREEN, BLUE, YELLOW, ORANGE, GREEN_LIGHT, "#5AA9E6", "#A7C957"]
CHART_CONFIG = {"displayModeBar": False, "responsive": True}

def metric_card(icon, label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def info_card(title, body, card_type="green-card"):
    st.markdown(
        f"""
        <div class="info-card {card_type}">
            <h3>{title}</h3>
            <p>{body}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

def status_class(category):
    if category == "Sangat Potensial":
        return "status-high"
    if category == "Potensial":
        return "status-mid"
    if category == "Berkembang":
        return "status-dev"
    return "status-low"

def progress_card(label, value, category):
    cls = status_class(category)
    st.markdown(
        f"""
        <div class="sector-card">
            <span class="status-badge {cls}">{category}</span>
            <h3>{label}</h3>
            <div class="progress-wrap">
                <div class="progress-bar" style="width:{value}%;"></div>
            </div>
            <div class="progress-label">Indeks Potensi: {value}/100</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def plotly_layout(fig, height=450):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Inter, Segoe UI, Arial", color=INK, size=13),
        title_font=dict(size=21, color=GREEN_DARK, family="Inter, Segoe UI, Arial"),
        margin=dict(l=25, r=25, t=70, b=35),
        hoverlabel=dict(bgcolor="white", bordercolor=GREEN, font_size=13, font_family="Inter", font_color=INK),
        legend=dict(
            font=dict(color=INK, size=13),
            title=dict(font=dict(color=GREEN_DARK, size=14)),
            bgcolor="rgba(255,255,255,0.86)",
            bordercolor="rgba(18,130,76,0.22)",
            borderwidth=1
        )
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False,
        tickfont=dict(color=INK, size=13),
        title_font=dict(color=GREEN_DARK, size=15),
        linecolor="rgba(6,78,47,0.35)",
        tickcolor="rgba(6,78,47,0.35)"
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False,
        tickfont=dict(color=INK, size=13),
        title_font=dict(color=GREEN_DARK, size=15),
        linecolor="rgba(6,78,47,0.35)",
        tickcolor="rgba(6,78,47,0.35)"
    )
    return fig

def rank_cards(df):
    ordered = df.sort_values("Indeks_Potensi", ascending=False).reset_index(drop=True)
    for i, row in ordered.head(5).iterrows():
        st.markdown(
            f"""
            <div class="rank-card">
                <b>#{i+1} {row['Ikon']} {row['Sektor']} — {int(row['Indeks_Potensi'])}/100</b><br>
                <span>{row['Kategori']} • Kapasitas {row['Kapasitas_GW']} GW</span>
            </div>
            """,
            unsafe_allow_html=True
        )

st.sidebar.markdown("## 🌱 Green Jobs")
st.sidebar.markdown("**Indonesia 2030 Dashboard**")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Pilih Menu",
    [
        "1. Overview Green Jobs",
        "2. Tren Transisi Energi",
        "3. Peluang Green Jobs",
        "4. Sektor & Wilayah Potensial",
        "5. Metodologi & Sumber Data"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Versi interaktif dari poster infografis Green Jobs Indonesia.")

if menu == "1. Overview Green Jobs":
    st.markdown("""
    <div class="hero">
        <h1>GREEN JOBS INDONESIA 2030</h1>
        <p>Peluang kerja hijau di balik transisi energi nasional. Dashboard ini membantu pengguna mengeksplorasi angka kunci, sektor potensial, wilayah, tantangan SDM, dan sumber data secara interaktif.</p>
        <div class="badge-row">
            <span class="badge">⚡ Transisi Energi</span>
            <span class="badge">🌱 Green Jobs</span>
            <span class="badge">🎓 Green Skills</span>
            <span class="badge">📊 Data Storytelling</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("🔋", "Bauran EBT", "17,89%", "Angka utama transisi energi pada poster.")
    with c2: metric_card("⚡", "Kapasitas Baru", "69,5 GW", "Rencana penambahan kapasitas RUPTL 2025–2034.")
    with c3: metric_card("🌿", "EBT + Storage", "76%", "Porsi dari total penambahan kapasitas baru.")
    with c4: metric_card("👷", "Potensi Tenaga Kerja", "±1,7 juta", "Estimasi peluang kerja dari implementasi RUPTL.")

    st.markdown('<div class="section-title">Storyline Dashboard</div>', unsafe_allow_html=True)
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown("""
        <div class="timeline">
            <div class="timeline-item"><div class="timeline-dot">1</div><div class="timeline-text"><b>Transisi energi sedang berlangsung.</b><br>Bauran energi terbarukan meningkat dan menjadi dasar perubahan ekonomi.</div></div>
            <div class="timeline-item"><div class="timeline-dot">2</div><div class="timeline-text"><b>Green jobs muncul sebagai peluang baru.</b><br>Implementasi RUPTL membuka kebutuhan tenaga kerja di sektor pembangkit dan jaringan.</div></div>
            <div class="timeline-item"><div class="timeline-dot">3</div><div class="timeline-text"><b>Sektor dan wilayah perlu diprioritaskan.</b><br>PLTS, storage, PLTA, PLTB, dan geothermal memiliki kebutuhan kompetensi berbeda.</div></div>
            <div class="timeline-item"><div class="timeline-dot">4</div><div class="timeline-text"><b>Kesiapan SDM menjadi kunci.</b><br>Pelatihan, sertifikasi, literasi digital, dan green skills menentukan keberhasilan transisi energi.</div></div>
        </div>
        """, unsafe_allow_html=True)
    with right:
        info_card("Mengapa Dashboard Ini Penting?", "Poster memberikan ringkasan visual satu halaman. Dashboard ini memperluasnya dengan filter, insight otomatis, detail sektor, metodologi, dan sumber data agar pembaca dapat mengeksplorasi data secara mandiri.", "highlight-card")
        st.markdown("")
        info_card("Pesan Utama", "Transisi energi bukan hanya perubahan teknologi, tetapi juga peluang ekonomi baru yang membutuhkan kesiapan tenaga kerja hijau.", "green-card")

    st.markdown('<div class="section-title">Sektor Energi Bersih yang Menjadi Motor Green Jobs</div>', unsafe_allow_html=True)
    fig = px.bar(
        sektor.sort_values("Kapasitas_GW", ascending=True),
        x="Kapasitas_GW",
        y="Sektor",
        text="Kapasitas_GW",
        color="Kategori",
        color_discrete_map={"Sangat Potensial": GREEN, "Potensial": BLUE, "Berkembang": YELLOW, "Perlu Penguatan": RED},
        labels={"Kapasitas_GW": "Kapasitas / Potensi (GW)", "Sektor": "Sektor"},
        title="Rencana Penambahan Kapasitas EBT dan Storage"
    )
    fig.update_traces(texttemplate="%{text} GW", textposition="outside", textfont=dict(color=INK, size=13))
    fig = plotly_layout(fig, 470)
    st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)

elif menu == "2. Tren Transisi Energi":
    st.markdown('<div class="section-title">Tren Transisi Energi</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Gunakan filter untuk memilih rentang tahun dan melihat perubahan bauran energi terbarukan.</p>', unsafe_allow_html=True)

    min_year, max_year = int(ebt["Tahun"].min()), int(ebt["Tahun"].max())
    year_range = st.slider("Pilih rentang tahun", min_year, max_year, (min_year, max_year))
    filtered = ebt[(ebt["Tahun"] >= year_range[0]) & (ebt["Tahun"] <= year_range[1])].copy()

    latest = filtered.sort_values("Tahun").iloc[-1]
    earliest = filtered.sort_values("Tahun").iloc[0]
    change = latest["Bauran_EBT"] - earliest["Bauran_EBT"]
    growth_pct = (change / earliest["Bauran_EBT"]) * 100 if earliest["Bauran_EBT"] else 0

    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("📅", "Tahun Akhir", str(int(latest["Tahun"])), latest["Status"])
    with c2: metric_card("🌱", "Bauran EBT", f"{latest['Bauran_EBT']:.2f}%", "Nilai pada tahun akhir terpilih.")
    with c3: metric_card("📈", "Kenaikan", f"{change:.2f} poin", "Dibanding tahun awal terpilih.")
    with c4: metric_card("🚀", "Pertumbuhan Relatif", f"{growth_pct:.1f}%", "Perubahan relatif dari tahun awal.")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=filtered["Tahun"],
        y=filtered["Bauran_EBT"],
        mode="lines+markers+text",
        text=[f"{x:.2f}%" for x in filtered["Bauran_EBT"]],
        textposition="top center",
        textfont=dict(color=INK, size=13),
        line=dict(color=GREEN, width=5),
        marker=dict(size=13, color=YELLOW, line=dict(width=3, color=GREEN_DARK)),
        fill="tozeroy",
        fillcolor="rgba(18,130,76,0.14)",
        hovertemplate="<b>%{x}</b><br>Bauran EBT: %{y:.2f}%<extra></extra>"
    ))
    fig.update_layout(title="Bauran Energi Terbarukan Indonesia", xaxis_title="Tahun", yaxis_title="Bauran EBT (%)")
    fig = plotly_layout(fig, 480)
    st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)

    colA, colB = st.columns([1.2, 1])
    with colA:
        info_card("Insight Otomatis", f"Dalam rentang {year_range[0]}–{year_range[1]}, bauran EBT meningkat sebesar {change:.2f} poin. Kenaikan ini menunjukkan arah transisi energi yang semakin kuat dan berpotensi memperbesar kebutuhan tenaga kerja hijau.", "green-card")
    with colB:
        info_card("Catatan Data", "Angka tahun 2026 mengikuti sumber yang digunakan pada poster. Jika terdapat dokumen final terbaru, nilai dapat diperbarui langsung melalui file data_ebt.csv.", "blue-card")

elif menu == "3. Peluang Green Jobs":
    st.markdown('<div class="section-title">Peluang Green Jobs dari RUPTL 2025–2034</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Bagian ini menunjukkan bagaimana transisi energi dapat membuka peluang kerja baru, terutama pada sektor pembangkitan energi bersih.</p>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1: metric_card("👥", "Total Potensi Tenaga Kerja", "±1,7 juta", "Estimasi dari implementasi RUPTL 2025–2034.")
    with c2: metric_card("🌱", "Green Jobs Pembangkit", "±760 ribu", "Estimasi pekerjaan hijau pada sektor pembangkit.")
    with c3: metric_card("🎯", "Porsi Green Jobs", "91%", "Dari tenaga kerja sektor pembangkitan.")

    left, right = st.columns([1.1, 1])
    with left:
        bar_df = jobs[jobs["Kategori"] != "Green Jobs Sektor Pembangkitan"].copy()
        fig = px.bar(
            bar_df, x="Kategori", y="Tenaga_Kerja", color="Kategori",
            color_discrete_sequence=[GREEN, BLUE], text="Tenaga_Kerja",
            title="Estimasi Tenaga Kerja Berdasarkan Segmen"
        )
        fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside", textfont=dict(color=INK, size=13))
        fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Tenaga Kerja")
        fig = plotly_layout(fig, 470)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)

    with right:
        green = 760000
        non_green = 836696 - 760000
        pie_df = pd.DataFrame({"Kategori": ["Green Jobs", "Non-Green Jobs"], "Jumlah": [green, non_green]})
        fig2 = px.pie(
            pie_df, names="Kategori", values="Jumlah", hole=0.62,
            color="Kategori", color_discrete_map={"Green Jobs": GREEN, "Non-Green Jobs": "#DCE7DF"},
            title="Komposisi Green Jobs pada Sektor Pembangkitan"
        )
        fig2.update_traces(textinfo="percent+label", pull=[0.04, 0], textfont=dict(color=INK, size=14))
        fig2 = plotly_layout(fig2, 470)
        st.plotly_chart(fig2, use_container_width=True, config=CHART_CONFIG)

    st.markdown('<div class="section-title">Tantangan SDM: Skill yang Dibutuhkan</div>', unsafe_allow_html=True)
    fig3 = px.bar(
        skills.sort_values("Tingkat_Kebutuhan", ascending=True),
        x="Tingkat_Kebutuhan", y="Skill", orientation="h",
        color="Kelompok", color_discrete_map={"Digital": BLUE, "Green Skills": GREEN, "Technical": YELLOW},
        text="Tingkat_Kebutuhan", title="Keterampilan yang Dibutuhkan untuk Green Jobs"
    )
    fig3.update_traces(texttemplate="%{text}%", textposition="outside", textfont=dict(color=INK, size=13))
    fig3.update_layout(xaxis_title="Tingkat Kebutuhan (%)", yaxis_title="")
    fig3 = plotly_layout(fig3, 440)
    st.plotly_chart(fig3, use_container_width=True, config=CHART_CONFIG)

    info_card("Insight", "Peluang kerja hijau tidak otomatis dapat dimanfaatkan tanpa kesiapan SDM. Keterampilan digital, teknis, keselamatan kerja, dan pemahaman keberlanjutan perlu dikembangkan melalui pelatihan, sertifikasi, dan kurikulum yang relevan.", "highlight-card")

elif menu == "4. Sektor & Wilayah Potensial":
    st.markdown('<div class="section-title">Sektor & Wilayah Potensial</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Pilih sektor untuk melihat potensi, tantangan, skill utama, dan rekomendasi yang sesuai.</p>', unsafe_allow_html=True)

    selected_sector = st.selectbox("Pilih sektor", sektor["Sektor"].tolist())
    row = sektor[sektor["Sektor"] == selected_sector].iloc[0]

    a, b, c = st.columns([1, 1, 1])
    with a: metric_card(row["Ikon"], "Sektor Terpilih", selected_sector, "Detail di bawah berubah mengikuti pilihan sektor.")
    with b: metric_card("⚡", "Kapasitas", f"{row['Kapasitas_GW']} GW", "Rencana/potensi kapasitas berdasarkan data dashboard.")
    with c: metric_card("📊", "Kategori", row["Kategori"], "Kategori berdasarkan indeks olahan tim.")

    progress_card(f"{row['Ikon']} {selected_sector}", int(row["Indeks_Potensi"]), row["Kategori"])

    st.markdown("### Detail Sektor")
    d1, d2 = st.columns(2)
    with d1:
        st.markdown(f"""
        <div class="sector-card green-card">
            <h3>🌱 Peluang</h3>
            <p>{row['Peluang']}</p>
            <h3>🧠 Skill Utama</h3>
            <p>{row['Skill_Utama']}</p>
        </div>
        """, unsafe_allow_html=True)
    with d2:
        st.markdown(f"""
        <div class="sector-card blue-card">
            <h3>⚠️ Tantangan</h3>
            <p>{row['Tantangan']}</p>
            <h3>✅ Rekomendasi</h3>
            <p>{row['Rekomendasi']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")
    info_card("Insight Sektor", row["Insight"], "highlight-card")

    st.markdown('<div class="section-title">Perbandingan Sektor</div>', unsafe_allow_html=True)
    tab1, tab2, tab3, tab4 = st.tabs(["⚡ Kapasitas RUPTL", "🏆 Ranking Indeks", "🔎 Hubungan Data", "🧾 Data Tabel"])

    with tab1:
        fig = px.bar(
            sektor.sort_values("Kapasitas_GW", ascending=False),
            x="Sektor", y="Kapasitas_GW", color="Kategori", text="Kapasitas_GW",
            color_discrete_map={"Sangat Potensial": GREEN, "Potensial": BLUE, "Berkembang": YELLOW, "Perlu Penguatan": RED},
            title="Kapasitas/Potensi Berdasarkan Sektor"
        )
        fig.update_traces(texttemplate="%{text} GW", textposition="outside", textfont=dict(color=INK, size=13))
        fig.update_layout(xaxis_tickangle=-20, yaxis_title="GW")
        fig = plotly_layout(fig, 470)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)

    with tab2:
        col_rank_chart, col_rank_text = st.columns([1.45, 0.75])
        with col_rank_chart:
            rank_df = sektor.sort_values("Indeks_Potensi", ascending=True)
            fig = px.bar(
                rank_df,
                x="Indeks_Potensi",
                y="Sektor",
                orientation="h",
                color="Kategori",
                text="Indeks_Potensi",
                color_discrete_map={"Sangat Potensial": GREEN, "Potensial": BLUE, "Berkembang": YELLOW, "Perlu Penguatan": RED},
                title="Ranking Indeks Potensi Penyerapan Green Jobs"
            )
            fig.update_traces(texttemplate="%{text}/100", textposition="outside", textfont=dict(color=INK, size=13))
            fig.update_layout(xaxis_title="Indeks Potensi (0–100)", yaxis_title="", xaxis_range=[0, 105])
            fig = plotly_layout(fig, 500)
            st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
        with col_rank_text:
            info_card("Cara Membaca", "Semakin tinggi indeks, semakin besar potensi sektor tersebut dalam mendukung penyerapan green jobs berdasarkan olahan tim. Indeks ini bukan peringkat resmi pemerintah.", "blue-card")
            st.markdown("")
            rank_cards(sektor)

    with tab3:
        fig = px.scatter(
            sektor, x="Kapasitas_GW", y="Indeks_Potensi", size="Indeks_Potensi",
            color="Kategori", text="Ikon", hover_name="Sektor",
            color_discrete_map={"Sangat Potensial": GREEN, "Potensial": BLUE, "Berkembang": YELLOW, "Perlu Penguatan": RED},
            title="Hubungan Kapasitas dan Indeks Potensi"
        )
        fig.update_traces(textposition="middle center", marker=dict(line=dict(width=2, color="white")))
        fig.update_layout(xaxis_title="Kapasitas/Potensi (GW)", yaxis_title="Indeks Potensi")
        fig = plotly_layout(fig, 500)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
        info_card("Catatan", "Grafik ini digunakan untuk analisis lanjutan: sektor dengan kapasitas besar belum tentu otomatis memiliki indeks tertinggi jika tantangan SDM atau kesiapan teknologinya masih besar.", "highlight-card")

    with tab4:
        st.dataframe(
            sektor[["Sektor", "Kapasitas_GW", "Indeks_Potensi", "Kategori", "Skill_Utama"]],
            use_container_width=True,
            hide_index=True
        )

    st.markdown('<div class="section-title">Wilayah Potensial</div>', unsafe_allow_html=True)
    st.caption("Pemetaan wilayah bersifat indikatif berdasarkan basis industri, potensi energi, dan arah investasi hijau.")

    w1, w2 = st.columns([1.1, 1])
    with w1:
        figw = px.bar(
            wilayah.sort_values("Skor_Indikatif", ascending=True),
            x="Skor_Indikatif", y="Wilayah", orientation="h", color="Kategori",
            text="Skor_Indikatif", color_discrete_sequence=PALETTE,
            title="Skor Indikatif Wilayah Potensial"
        )
        figw.update_traces(texttemplate="%{text}", textposition="outside", textfont=dict(color=INK, size=13))
        figw.update_layout(xaxis_title="Skor Indikatif", yaxis_title="", xaxis_range=[0, 100])
        figw = plotly_layout(figw, 460)
        st.plotly_chart(figw, use_container_width=True, config=CHART_CONFIG)
    with w2:
        selected_region = st.selectbox("Pilih wilayah", wilayah["Wilayah"].tolist())
        reg = wilayah[wilayah["Wilayah"] == selected_region].iloc[0]
        st.markdown(f"""
        <div class="sector-card highlight-card">
            <h3>{reg['Ikon']} {reg['Wilayah']}</h3>
            <p><b>Kategori:</b> {reg['Kategori']}</p>
            <p><b>Basis potensi:</b> {reg['Basis_Potensi']}</p>
            <div class="progress-wrap">
                <div class="progress-bar" style="width:{int(reg['Skor_Indikatif'])}%;"></div>
            </div>
            <div class="progress-label">Skor indikatif: {int(reg['Skor_Indikatif'])}/100</div>
        </div>
        """, unsafe_allow_html=True)

elif menu == "5. Metodologi & Sumber Data":
    st.markdown('<div class="section-title">Metodologi & Sumber Data</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Bagian ini menjelaskan dasar pengolahan data agar poster dan dashboard tetap transparan secara akademik.</p>', unsafe_allow_html=True)

    tabA, tabB, tabC = st.tabs(["🧪 Metodologi", "📚 Sumber Data", "✅ Etika Data"])

    with tabA:
        info_card("1. Pengumpulan Data", "Data dikumpulkan dari sumber yang relevan dengan transisi energi, RUPTL 2025–2034, green jobs, dan keterampilan tenaga kerja hijau. Data utama dipakai untuk KPI, grafik tren, sektor potensial, dan narasi rekomendasi.", "green-card")
        st.markdown("")
        info_card("2. Pengelompokan Data", "Data dikelompokkan menjadi lima tema: tren energi terbarukan, peluang green jobs, sektor potensial, wilayah potensial, serta tantangan SDM dan green skills.", "blue-card")
        st.markdown("")
        info_card("3. Indeks Potensi Sektor", "Indeks potensi sektor 0–100 adalah hasil olahan tim berdasarkan kapasitas rencana pengembangan, relevansi terhadap transisi energi, kebutuhan tenaga kerja, dan kebutuhan green skills. Indeks ini bukan peringkat resmi dari lembaga pemerintah.", "highlight-card")
        st.markdown("")
        info_card("4. Pemetaan Wilayah", "Wilayah potensial disusun secara indikatif berdasarkan basis industri, potensi energi terbarukan, rantai pasok, serta peluang pengembangan ekonomi hijau. Pemetaan ini digunakan sebagai narasi eksploratif, bukan klaim peringkat resmi nasional.", "warning-card")

    with tabB:
        st.dataframe(sources, use_container_width=True, hide_index=True)
        st.markdown("""
        <div class="source-card">
            <h3>Link Sumber yang Digunakan</h3>
            <p>
            • ESDM/EBTKE: RUPTL dan target 76% penambahan kapasitas dari EBT + storage.<br>
            • PLN: Potensi 91% green jobs dari sektor pembangkit listrik.<br>
            • Kompas Lestari: Narasi kebutuhan peningkatan kapasitas SDM.<br>
            • Databoks/Katadata: Bauran energi baru terbarukan 2025.<br>
            • Antara: Angka 17,89% bauran energi.<br>
            • ILO/Bappenas/Deloitte: Definisi green jobs, just transition, dan green skills.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with tabC:
        info_card("Prinsip Etika Data", "Dashboard ini tidak mengubah data sumber menjadi klaim baru tanpa penjelasan. Angka resmi digunakan untuk KPI dan grafik utama, sedangkan indeks sektor serta pemetaan wilayah diberi label sebagai hasil olahan/indikatif.", "green-card")
        st.markdown("")
        info_card("Hubungan dengan Poster", "Poster dapat tetap ringkas, sementara detail metodologi dan sumber lengkap diletakkan pada dashboard agar pembaca dapat mengeksplorasi data secara mandiri.", "highlight-card")
        st.markdown("")
        info_card("Cara Memperbarui Data", "Jika tim menemukan data terbaru, cukup ubah file CSV seperti data_ebt.csv, data_sektor.csv, atau data_sources.csv. Struktur dashboard tidak perlu diubah.", "blue-card")
