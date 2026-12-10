"""
AdilAI — Dasbor Audit dan Mitigasi Bias Algoritma pada Layanan Akademik (Topik B).

Purwarupa edukatif untuk mengaudit model klasifikasi Logistic Regression yang dilatih
mereproduksi pola alokasi beasiswa historis (`Scholarship holder` pada UCI #697).
"""

from __future__ import annotations

from typing import Any

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.data_loader import (
    CATEGORICAL_PRE_ENROLLMENT,
    DEFAULT_DATA_PATH,
    DISPLACED_LABELS,
    EXCLUDED_COLUMNS_INFO,
    GENDER_LABELS,
    NUMERIC_PRE_ENROLLMENT,
    RANDOM_STATE,
    TEST_SIZE,
    DatasetValidationError,
    load_dataset,
    prepare_split,
    summarize_dataset,
)
from src.ethics import (
    HEURISTIC_DISPARITY_ALERT,
    HEURISTIC_HIGH_FNR,
    HEURISTIC_LOW_BAL_ACC,
    HEURISTIC_LOW_RECALL,
    VERIFIED_ISLAMIC_REFERENCES,
    build_markdown_audit_report,
    generate_ethical_observations,
)
from src.fairness import (
    compare_audits,
    evaluate_model,
    subgroup_dict_to_dataframe,
)
from src.mitigation import compute_reweighing_weights
from src.modeling import (
    ModelTrainingError,
    extract_top_coefficients,
    train_baseline_model,
    train_reweighed_model,
)

# Design System Tokens (75% Swiss Editorial Research / 25% Institutional Dashboard)
COLOR_CANVAS = "#F5F5F0"
COLOR_SURFACE = "#FFFFFF"
COLOR_TEXT_PRIMARY = "#18392E"
COLOR_TEXT_SECONDARY = "#656A63"
COLOR_TEXT_MUTED = "#72776F"
COLOR_BORDER = "#CFD4CB"
COLOR_ACCENT = "#315F4E"
COLOR_ACCENT_SUBTLE = "#E8EDE5"

COLOR_BASELINE = "#B6BDB5"
COLOR_MITIGATED = "#315F4E"
COLOR_NEGATIVE_COEF = "#8C4A3E"

SERIF_STACK = 'Georgia, Cambria, "Times New Roman", Times, serif'
SANS_STACK = '"Segoe UI", -apple-system, BlinkMacSystemFont, Arial, sans-serif'

st.set_page_config(
    page_title="AdilAI — Audit Bias Algoritma Layanan Akademik",
    layout="wide",
)


def _inject_editorial_styles() -> None:
    """Apply restrained Swiss-editorial styling using maintainable selectors."""
    st.markdown(
        f"""
        <style>
        html, body, [class*="css"] {{
            font-family: {SANS_STACK};
            color: {COLOR_TEXT_PRIMARY};
        }}
        [data-testid="stAppViewContainer"] {{
            background-color: {COLOR_CANVAS};
            overflow-x: hidden;
        }}
        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stAppDeployButton"] {{
            display: none !important;
        }}
        .block-container,
        [data-testid="stMainBlockContainer"] {{
            width: min(90vw, 1440px);
            max-width: 1440px !important;
            margin-left: auto;
            margin-right: auto;
            padding-top: 2.25rem;
            padding-bottom: 3rem;
            padding-left: clamp(1rem, 3vw, 2.5rem);
            padding-right: clamp(1rem, 3vw, 2.5rem);
            box-sizing: border-box;
        }}
        /* Compact brand header */
        .adilai-brand-wrap {{
            display: flex;
            flex-wrap: wrap;
            align-items: baseline;
            justify-content: space-between;
            gap: 0.75rem;
            padding-bottom: 0.65rem;
            border-bottom: 1px solid {COLOR_BORDER};
            margin-bottom: 0.9rem;
        }}
        .adilai-brand-sub {{
            font-size: 0.85rem;
            color: {COLOR_TEXT_SECONDARY};
            letter-spacing: 0.01em;
        }}
        h1, .adilai-serif-heading {{
            font-family: {SERIF_STACK};
            color: {COLOR_TEXT_PRIMARY};
            font-weight: 600;
            letter-spacing: -0.015em;
            line-height: 1.18;
        }}
        h1 {{
            font-size: 1.85rem !important;
            margin: 0 !important;
            padding: 0 !important;
        }}
        .adilai-hero-heading {{
            font-family: {SERIF_STACK};
            font-size: 2.35rem;
            font-weight: 600;
            color: {COLOR_TEXT_PRIMARY};
            line-height: 1.14;
            letter-spacing: -0.02em;
            margin: 0.25rem 0 0.75rem 0;
        }}
        .adilai-section-heading {{
            font-family: {SERIF_STACK};
            font-size: 1.65rem;
            font-weight: 600;
            color: {COLOR_TEXT_PRIMARY};
            line-height: 1.22;
            letter-spacing: -0.015em;
            margin: 0.2rem 0 0.65rem 0;
        }}
        h2, h3, h4 {{
            font-family: {SERIF_STACK};
            color: {COLOR_TEXT_PRIMARY};
            font-weight: 600;
        }}
        .adilai-eyebrow {{
            font-family: {SANS_STACK};
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.11em;
            text-transform: uppercase;
            color: {COLOR_TEXT_MUTED};
            margin-top: 0.45rem;
            margin-bottom: 0.15rem;
        }}
        .adilai-lead {{
            font-size: 0.98rem;
            line-height: 1.6;
            color: {COLOR_TEXT_SECONDARY};
            max-width: 78ch;
            margin-bottom: 1.15rem;
        }}
        [data-testid="stTabs"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stTabs"] [data-testid="stMarkdownContainer"] li {{
            max-width: 78ch;
        }}
        [data-testid="stAlert"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stMetric"] p {{
            max-width: 100%;
        }}
        .adilai-rule {{
            border: 0;
            border-top: 1px solid {COLOR_BORDER};
            margin: 1.35rem 0;
        }}
        /* Underlined editorial tab navigation */
        [data-baseweb="tab-list"] {{
            gap: 1.65rem;
            border-bottom: 1px solid {COLOR_BORDER};
            background-color: transparent;
            padding-bottom: 0;
            margin-bottom: 1.1rem;
        }}
        [data-baseweb="tab"] {{
            font-family: {SANS_STACK};
            font-size: 0.90rem;
            font-weight: 500;
            color: {COLOR_TEXT_SECONDARY};
            background-color: transparent !important;
            border-radius: 0 !important;
            padding: 0.55rem 0.1rem;
            border-bottom: 2px solid transparent;
        }}
        [data-baseweb="tab"][aria-selected="true"] {{
            color: {COLOR_TEXT_PRIMARY} !important;
            font-weight: 600;
            border-bottom: 2px solid {COLOR_ACCENT} !important;
        }}
        [data-baseweb="tab-highlight"] {{
            background-color: {COLOR_ACCENT} !important;
        }}
        /* Restrained metric blocks */
        [data-testid="stMetric"] {{
            background-color: {COLOR_SURFACE};
            border: 1px solid {COLOR_BORDER};
            border-radius: 2px;
            padding: 0.95rem 1.05rem;
        }}
        [data-testid="stMetricLabel"] p {{
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: {COLOR_TEXT_MUTED};
        }}
        [data-testid="stMetricValue"] {{
            font-family: {SANS_STACK};
            font-variant-numeric: tabular-nums;
            font-size: 1.65rem;
            font-weight: 600;
            color: {COLOR_TEXT_PRIMARY};
        }}
        [data-testid="stMetricDelta"] {{
            font-variant-numeric: tabular-nums;
            font-size: 0.82rem;
            color: {COLOR_TEXT_SECONDARY};
        }}
        /* Clean editorial surfaces for charts and tables */
        [data-testid="stPlotlyChart"], [data-testid="stDataFrame"], [data-testid="stTable"] {{
            background-color: {COLOR_SURFACE};
            border: 1px solid {COLOR_BORDER};
            border-radius: 2px;
            padding: 0.35rem;
        }}
        [data-testid="stTable"] table {{
            font-size: 0.88rem;
            color: {COLOR_TEXT_PRIMARY};
        }}
        [data-testid="stTable"] th {{
            background-color: {COLOR_ACCENT_SUBTLE} !important;
            color: {COLOR_TEXT_PRIMARY} !important;
            font-weight: 600;
            border-bottom: 1px solid {COLOR_BORDER} !important;
        }}
        [data-testid="stTable"] td {{
            border-bottom: 1px solid {COLOR_ACCENT_SUBTLE} !important;
            vertical-align: top;
        }}
        /* Restrained alert callouts */
        [data-testid="stAlert"] {{
            border-radius: 2px;
            border-width: 1px;
            box-shadow: none;
        }}
        .adilai-insight-col {{
            background-color: {COLOR_SURFACE};
            border: 1px solid {COLOR_BORDER};
            border-top: 2px solid {COLOR_ACCENT};
            border-radius: 2px;
            padding: 1.05rem 1.15rem;
        }}
        .adilai-insight-title {{
            font-family: {SERIF_STACK};
            font-size: 1.04rem;
            font-weight: 600;
            color: {COLOR_TEXT_PRIMARY};
            margin-bottom: 0.45rem;
        }}
        .adilai-insight-body {{
            font-size: 0.90rem;
            line-height: 1.55;
            color: {COLOR_TEXT_SECONDARY};
            margin: 0;
        }}
        .stDownloadButton button {{
            background-color: {COLOR_ACCENT};
            color: {COLOR_SURFACE};
            border: 1px solid {COLOR_ACCENT};
            border-radius: 2px;
            font-weight: 500;
        }}
        .stDownloadButton button:hover {{
            background-color: {COLOR_TEXT_PRIMARY};
            border-color: {COLOR_TEXT_PRIMARY};
            color: {COLOR_SURFACE};
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def _style_editorial_figure(fig: go.Figure, height: int = 360) -> go.Figure:
    """Apply consistent Swiss-editorial styling to all Plotly figures."""
    fig.update_layout(
        paper_bgcolor=COLOR_SURFACE,
        plot_bgcolor=COLOR_SURFACE,
        font=dict(family=SANS_STACK, color=COLOR_TEXT_PRIMARY, size=12),
        title_font=dict(family=SERIF_STACK, color=COLOR_TEXT_PRIMARY, size=15),
        margin=dict(l=16, r=16, t=46, b=24),
        height=height,
        legend=dict(
            bgcolor="rgba(255,255,255,0)",
            borderwidth=0,
            font=dict(size=11, color=COLOR_TEXT_SECONDARY),
        ),
    )
    fig.update_xaxes(
        showline=True,
        linecolor=COLOR_BORDER,
        gridcolor=COLOR_ACCENT_SUBTLE,
        tickfont=dict(color=COLOR_TEXT_SECONDARY, size=11),
        title_font=dict(color=COLOR_TEXT_SECONDARY, size=12),
    )
    fig.update_yaxes(
        showline=False,
        gridcolor=COLOR_ACCENT_SUBTLE,
        zerolinecolor=COLOR_BORDER,
        tickfont=dict(color=COLOR_TEXT_SECONDARY, size=11),
        title_font=dict(color=COLOR_TEXT_SECONDARY, size=12),
    )
    return fig


def _fmt_metric(val: float | None, as_pct: bool = False) -> str:
    if val is None:
        return "Tidak terdefinisi"
    return f"{val * 100:.2f}%" if as_pct else f"{val:.4f}"


def _fmt_delta(val: float | None) -> str | None:
    if val is None:
        return None
    return f"{val:+.4f}"


def _fmt_pct_reduction(before: float | None, after: float | None) -> str | None:
    if before is None or after is None or before == 0:
        return None
    pct = ((after - before) / before) * 100.0
    return f"{after - before:+.4f} ({pct:+.1f}%)"


@st.cache_resource(show_spinner="Memuat dataset dan melatih model audit AdilAI...")
def run_audit_pipeline() -> dict[str, Any]:
    """Load UCI #697, create fixed split, train Baseline & Reweighed LogReg, and audit."""
    df = load_dataset(DEFAULT_DATA_PATH)
    summary = summarize_dataset(df)
    split = prepare_split(df, test_size=TEST_SIZE, random_state=RANDOM_STATE)

    baseline_model = train_baseline_model(split.X_train, split.y_train)
    reweighing_res = compute_reweighing_weights(split.y_train, split.s_gender_train)
    reweighed_model = train_reweighed_model(
        split.X_train, split.y_train, reweighing_res.weights
    )

    y_pred_base = baseline_model.predict(split.X_test)
    y_pred_rw = reweighed_model.predict(split.X_test)

    audits = {
        "Gender": {
            "is_secondary": False,
            "baseline": evaluate_model(
                split.y_test, y_pred_base, split.s_gender_test, GENDER_LABELS
            ),
            "reweighed": evaluate_model(
                split.y_test, y_pred_rw, split.s_gender_test, GENDER_LABELS
            ),
        },
        "Displaced": {
            "is_secondary": True,
            "baseline": evaluate_model(
                split.y_test, y_pred_base, split.s_displaced_test, DISPLACED_LABELS
            ),
            "reweighed": evaluate_model(
                split.y_test, y_pred_rw, split.s_displaced_test, DISPLACED_LABELS
            ),
        },
        "Age Group": {
            "is_secondary": True,
            "baseline": evaluate_model(split.y_test, y_pred_base, split.s_age_test),
            "reweighed": evaluate_model(split.y_test, y_pred_rw, split.s_age_test),
        },
    }

    top_coefs = extract_top_coefficients(baseline_model, top_n=12)

    return {
        "df": df,
        "summary": summary,
        "split": split,
        "reweighing": reweighing_res,
        "audits": audits,
        "top_coefs": top_coefs,
    }


def _render_header() -> None:
    col_brand, col_meta = st.columns([1.4, 2.6])
    with col_brand:
        st.title("AdilAI")
    with col_meta:
        st.markdown(
            "<div style='text-align: right; padding-top: 0.45rem; font-size: 0.84rem; "
            f"color: {COLOR_TEXT_SECONDARY};'>"
            "ICT dan Islam · Topik B · Audit Bias Klasifikasi pada Pola Beasiswa Historis (UCI #697)"
            "</div>",
            unsafe_allow_html=True,
        )
    st.markdown("<hr class='adilai-rule' style='margin-top: 0.35rem; margin-bottom: 0.9rem;'/>", unsafe_allow_html=True)


def _render_section_header(eyebrow: str, title: str, lead: str) -> None:
    st.markdown(f"<div class='adilai-eyebrow'>{eyebrow}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='adilai-section-heading'>{title}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='adilai-lead'>{lead}</div>", unsafe_allow_html=True)


def _render_tab_ringkasan(bundle: dict[str, Any]) -> None:
    summary = bundle["summary"]
    split = bundle["split"]
    gender_audit = bundle["audits"]["Gender"]
    base = gender_audit["baseline"]
    rw = gender_audit["reweighed"]
    comp = compare_audits(base, rw)

    b_dpd = base["fairness"]["demographic_parity_difference"]
    r_dpd = rw["fairness"]["demographic_parity_difference"]
    b_eod = base["fairness"]["equalized_odds_difference"]
    r_eod = rw["fairness"]["equalized_odds_difference"]

    st.markdown("<div class='adilai-eyebrow'>01 — RINGKASAN PENELITIAN</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='adilai-hero-heading'>Keadilan dalam pengambilan keputusan.</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<div class='adilai-lead'>"
        f"AdilAI mengaudit model <strong>Logistic Regression</strong> yang dilatih untuk mereproduksi pola historis "
        f"status penerima beasiswa (<code>Scholarship holder</code>) menggunakan <strong>14 fitur pra-pendaftaran</strong> "
        f"dari dataset publik UCI #697 (<code>{len(split.X_train):,}</code> data latih / <code>{len(split.X_test):,}</code> data uji), "
        f"serta mengevaluasi dampak mitigasi <em>pre-processing</em> <strong>Reweighing</strong> (Kamiran &amp; Calders, 2012) "
        f"dengan <code>Gender</code> sebagai atribut sensitif utama."
        f"</div>",
        unsafe_allow_html=True,
    )

    # Three restrained metric blocks
    col1, col2, col3 = st.columns(3)
    col1.metric(
        "Total Observasi (UCI #697)",
        f"{summary['n_rows']:,}",
        delta=f"{summary['n_positive']:,} penerima historis ({summary['positive_rate'] * 100:.2f}%)",
        delta_color="off",
        help="Jumlah keseluruhan catatan mahasiswa pada dataset UCI #697 (tanpa nilai hilang).",
    )
    col2.metric(
        "Demographic Parity Diff (Gender)",
        f"{_fmt_metric(b_dpd)} → {_fmt_metric(r_dpd)}",
        delta=_fmt_pct_reduction(b_dpd, r_dpd),
        delta_color="off",
        help="Perubahan selisih laju prediksi positif antar-gender (Baseline → Reweighed).",
    )
    col3.metric(
        "Equalized Odds Diff (Gender)",
        f"{_fmt_metric(b_eod)} → {_fmt_metric(r_eod)}",
        delta=_fmt_pct_reduction(b_eod, r_eod),
        delta_color="off",
        help="Perubahan selisih maksimum TPR/FPR antar-gender (Baseline → Reweighed).",
    )

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)

    # Clean Baseline vs. Reweighing comparison chart
    comp_rows = [
        {"Metrik": "Accuracy", "Model": "Baseline", "Nilai": base["overall"]["accuracy"]},
        {"Metrik": "Accuracy", "Model": "Reweighing", "Nilai": rw["overall"]["accuracy"]},
        {"Metrik": "Balanced Accuracy", "Model": "Baseline", "Nilai": base["overall"]["balanced_accuracy"]},
        {"Metrik": "Balanced Accuracy", "Model": "Reweighing", "Nilai": rw["overall"]["balanced_accuracy"]},
        {"Metrik": "Recall", "Model": "Baseline", "Nilai": base["overall"]["recall"]},
        {"Metrik": "Recall", "Model": "Reweighing", "Nilai": rw["overall"]["recall"]},
        {"Metrik": "DPD (Gender)", "Model": "Baseline", "Nilai": b_dpd},
        {"Metrik": "DPD (Gender)", "Model": "Reweighing", "Nilai": r_dpd},
        {"Metrik": "EOD (Gender)", "Model": "Baseline", "Nilai": b_eod},
        {"Metrik": "EOD (Gender)", "Model": "Reweighing", "Nilai": r_eod},
    ]
    comp_df = pd.DataFrame([r for r in comp_rows if r["Nilai"] is not None])
    fig_overview = px.bar(
        comp_df,
        x="Metrik",
        y="Nilai",
        color="Model",
        barmode="group",
        text_auto=".4f",
        color_discrete_map={"Baseline": COLOR_BASELINE, "Reweighing": COLOR_MITIGATED},
        title="Perbandingan Kinerja Klasifikasi dan Disparitas (Baseline vs. Reweighing)",
    )
    fig_overview.update_traces(textposition="outside")
    fig_overview.update_yaxes(range=[0, 0.92])
    fig_overview.update_xaxes(title="")
    _style_editorial_figure(fig_overview, height=370)
    st.plotly_chart(fig_overview, use_container_width=True)

    # Editorial research insight highlighting fairness-performance trade-off
    c_left, c_right = st.columns(2)
    with c_left:
        st.markdown(
            f"""
            <div class='adilai-insight-col'>
                <div class='adilai-insight-title'>Disparitas Tetap Ada Tanpa Gender sebagai Fitur Input</div>
                <p class='adilai-insight-body'>
                    Meski <code>Gender</code> tidak dimasukkan ke dalam 14 fitur input model, disparitas tetap muncul
                    pada model Baseline (<code>DPD = {_fmt_metric(b_dpd)}</code>, <code>EOD = {_fmt_metric(b_eod)}</code>).
                    Hubungan proksi tidak langsung melalui fitur lain (seperti program studi atau latar belakang orang tua)
                    masuk akal secara konseptual, namun mekanisme kausal tersebut belum dibuktikan secara empiris di sini.
                    Selain itu, <em>Recall</em> Baseline hanya <code>{_fmt_metric(base['overall']['recall'])}</code> dan turun menjadi
                    <code>{_fmt_metric(rw['overall']['recall'])}</code> setelah mitigasi.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c_right:
        if comp["leveling_down_detected"]:
            ld = comp["leveling_down_details"]
            insight_text = (
                f"Reweighing menurunkan DPD dan EOD sekaligus menurunkan Accuracy "
                f"(<code>{_fmt_metric(base['overall']['accuracy'])}</code> → <code>{_fmt_metric(rw['overall']['accuracy'])}</code>) "
                f"dan Balanced Accuracy (<code>{_fmt_metric(base['overall']['balanced_accuracy'])}</code> → "
                f"<code>{_fmt_metric(rw['overall']['balanced_accuracy'])}</code>). "
                f"Penurunan disparitas disertai <strong>efek leveling down</strong>: TPR <code>{ld['highest_tpr_group']}</code> "
                f"turun dari <code>{ld['highest_tpr_before']:.4f}</code> ke <code>{ld['highest_tpr_after']:.4f}</code>, "
                f"sementara TPR <code>{ld['lowest_tpr_group']}</code> tetap di <code>{ld['lowest_tpr_after']:.4f}</code>. "
                f"Artinya, penurunan disparitas metrik tidak serta-merta meningkatkan TPR kelompok dengan laju deteksi lebih rendah."
            )
        else:
            insight_text = (
                "Perbandingan Baseline dan Reweighing menunjukkan pertukaran (<em>trade-off</em>) antara metrik "
                "keadilan statistik dan kinerja klasifikasi yang perlu ditinjau secara substantif."
            )
        st.markdown(
            f"""
            <div class='adilai-insight-col'>
                <div class='adilai-insight-title'>Pertukaran Keadilan–Kinerja &amp; Efek Leveling Down</div>
                <p class='adilai-insight-body'>{insight_text}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)

    # Educational-use disclaimer and methodological limitations
    st.warning(
        "**Peringatan Penggunaan Edukatif:** AdilAI adalah purwarupa pendukung pembelajaran dan audit bias, "
        "**bukan sistem penentu kelayakan beasiswa otomatis**. Variabel target `Scholarship holder` merepresentasikan "
        "**status penerima beasiswa historis**, bukan kelayakan objektif yang terverifikasi. Metrik keadilan tidak "
        "membuktikan adanya diskriminasi hukum maupun menjadi sertifikasi kepatuhan syariah."
    )
    st.caption(
        "Batasan ringkas: (1) UCI #697 tidak memuat pendapatan rumah tangga numerik—pengaruhnya terhadap rendahnya recall bersifat hipotetis; "
        "(2) urutan waktu pasti seluruh fitur pra-pendaftaran relatif terhadap penetapan beasiswa tidak sepenuhnya terdokumentasi; "
        "(3) ukuran subkelompok hanya mendukung audit deskriptif, bukan stabilitas inferensial."
    )


def _render_tab_eksplorasi(bundle: dict[str, Any]) -> None:
    summary = bundle["summary"]
    _render_section_header(
        "02 — EKSPLORASI DATASET",
        "Struktur dan distribusi historis UCI #697.",
        "Dataset <em>Predict Students' Dropout and Academic Success</em> (Realinho et al., 2022; lisensi CC BY 4.0). "
        "Target <code>Scholarship holder</code> merekam status historis penerima beasiswa pada institusi asal di Portugal, "
        "bukan kelayakan kebutuhan atau prestasi yang terverifikasi secara objektif.",
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Jumlah Baris", f"{summary['n_rows']:,}")
    m2.metric("Jumlah Kolom Mentah", f"{summary['n_cols']}")
    m3.metric("Nilai Hilang / Duplikat", f"{summary['n_missing']} / {summary['n_duplicates']}")
    m4.metric(
        "Penerima Historis (Y=1)",
        f"{summary['n_positive']:,}",
        delta=f"{summary['positive_rate'] * 100:.2f}% dari dataset",
        delta_color="off",
    )

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)
    st.markdown("#### Distribusi Subkelompok (Deskriptif)")
    st.caption(
        "Ukuran subkelompok memadai untuk analisis keadilan deskriptif, namun tidak menjamin stabilitas inferensial di seluruh irisan subkelompok."
    )

    selected_eda = st.selectbox(
        "Pilih atribut untuk melihat distribusi historis:",
        ["Gender", "Displaced", "Age Group"],
        key="eda_attr_select",
    )
    sub_df = summary["subgroups"][selected_eda].copy()
    sub_display = sub_df.copy()
    sub_display["Proporsi Penerima Historis (%)"] = (
        sub_display["Proporsi_Penerima_Historis"] * 100
    ).round(2)
    sub_display["Proporsi Dataset (%)"] = (sub_display["Proporsi_Dataset"] * 100).round(2)

    col_chart, col_tbl = st.columns([1.15, 1.0])
    with col_chart:
        fig = px.bar(
            sub_display,
            x="Subkelompok",
            y="Proporsi Penerima Historis (%)",
            text="Proporsi Penerima Historis (%)",
            color="Subkelompok",
            color_discrete_sequence=[COLOR_MITIGATED, COLOR_BASELINE, COLOR_TEXT_SECONDARY],
            title=f"Persentase Historis Scholarship Holder per {selected_eda}",
        )
        fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig.update_layout(
            showlegend=False,
            yaxis_range=[0, max(sub_display["Proporsi Penerima Historis (%)"]) * 1.28],
        )
        _style_editorial_figure(fig, height=340)
        st.plotly_chart(fig, use_container_width=True)
    with col_tbl:
        st.dataframe(
            sub_display[
                [
                    "Subkelompok",
                    "Jumlah",
                    "Penerima_Historis",
                    "Non_Penerima",
                    "Proporsi Penerima Historis (%)",
                    "Proporsi Dataset (%)",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)
    st.markdown("#### Seleksi Fitur Pra-Pendaftaran & Pencegahan Kebocoran Data")
    st.info(
        "**Catatan Kejujuran Metodologis (Timing Fitur):** Daftar fitur yang diizinkan (`14` fitur) sudah "
        "mengecualikan variabel pasca-pendaftaran yang jelas bocor (nilai SKS semester 1–2, status tunggakan, dan `Target`). "
        "Namun, urutan waktu pencatatan yang tepat antara setiap fitur pendaftaran dengan penetapan beasiswa pada data asli "
        "tidak sepenuhnya terdokumentasi di UCI #697."
    )
    st.markdown("**14 Fitur Input yang Digunakan (Tanpa `Gender`)**")
    st.markdown(
        "- **Numerik (4):** " + ", ".join(f"`{c}`" for c in NUMERIC_PRE_ENROLLMENT)
        + "\n- **Kategorikal (10):** " + ", ".join(f"`{c}`" for c in CATEGORICAL_PRE_ENROLLMENT)
    )
    st.markdown("**Kolom yang Dikecualikan dari Fitur Model**")
    st.table(pd.DataFrame(EXCLUDED_COLUMNS_INFO))


def _render_tab_evaluasi_baseline(bundle: dict[str, Any]) -> None:
    base = bundle["audits"]["Gender"]["baseline"]
    ov = base["overall"]
    cm = ov["confusion_matrix"]

    _render_section_header(
        "03 — EVALUASI MODEL BASELINE",
        "Kinerja Logistic Regression sebelum mitigasi.",
        "Model dilatih pada <code>3.539</code> data latih (tanpa atribut <code>Gender</code>) dan dievaluasi pada "
        "<code>885</code> data uji yang belum tersentuh.",
    )

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Accuracy", _fmt_metric(ov["accuracy"]))
    c2.metric("Balanced Accuracy", _fmt_metric(ov["balanced_accuracy"]))
    c3.metric("Precision", _fmt_metric(ov["precision"]))
    c4.metric("Recall", _fmt_metric(ov["recall"]))
    c5.metric("F1 Score", _fmt_metric(ov["f1"]))

    if ov["recall"] is not None and ov["recall"] < HEURISTIC_LOW_RECALL:
        st.warning(
            f"**Peringatan Keandalan Baseline:** Recall hanya `{ov['recall']:.4f}` "
            f"(`{cm['fn']}` dari `{cm['tp'] + cm['fn']}` penerima historis pada data uji terlewat sebagai False Negative). "
            "Ketiadaan fitur pendapatan rumah tangga dalam dataset dapat berkontribusi terhadap rendahnya daya prediksi ini, "
            "meskipun hubungan kausal tersebut belum dibuktikan secara empiris."
        )

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)
    left, right = st.columns([1, 1.3])
    with left:
        st.markdown("#### Confusion Matrix (Data Uji, n = 885)")
        z = [[cm["tn"], cm["fp"]], [cm["fn"], cm["tp"]]]
        fig_cm = px.imshow(
            z,
            x=["Prediksi: 0 (Non-Beasiswa)", "Prediksi: 1 (Beasiswa)"],
            y=["Aktual: 0 (Non-Beasiswa)", "Aktual: 1 (Beasiswa)"],
            text_auto=True,
            color_continuous_scale=[[0.0, COLOR_ACCENT_SUBTLE], [1.0, COLOR_ACCENT]],
            aspect="auto",
        )
        fig_cm.update_layout(coloraxis_showscale=False)
        _style_editorial_figure(fig_cm, height=350)
        st.plotly_chart(fig_cm, use_container_width=True)

    with right:
        st.markdown("#### 12 Koefisien Fitur Terbesar (Baseline LogReg)")
        coef_df = bundle["top_coefs"]
        fig_coef = px.bar(
            coef_df,
            x="Koefisien",
            y="Fitur_Terkode",
            color="Arah",
            orientation="h",
            color_discrete_map={
                "Positif (Menaikkan Peluang Prediksi 1)": COLOR_MITIGATED,
                "Negatif (Menurunkan Peluang Prediksi 1)": COLOR_NEGATIVE_COEF,
            },
        )
        _style_editorial_figure(fig_coef, height=370)
        fig_coef.update_layout(legend=dict(orientation="h", y=-0.22), yaxis_title="")
        st.plotly_chart(fig_coef, use_container_width=True)
        st.caption(
            "Koefisien hanya mencerminkan asosiasi linear pada data pelatihan (kode numerik program studi/pekerjaan orang tua), "
            "bukan hubungan sebab-akibat."
        )


def _render_tab_audit_mitigasi(bundle: dict[str, Any]) -> None:
    _render_section_header(
        "04 — AUDIT DAN MITIGASI BIAS",
        "Perbandingan Baseline terhadap Reweighing.",
        "<strong>Demographic Parity Difference (DPD)</strong> mengukur selisih <em>Selection Rate</em> antar-subkelompok (ideal 0); "
        "<strong>Equalized Odds Difference (EOD)</strong> mengukur selisih maksimum <em>TPR</em> dan <em>FPR</em> antar-subkelompok (ideal 0).",
    )

    attr = st.radio(
        "Pilih atribut sensitif yang diaudit:",
        ["Gender", "Displaced", "Age Group"],
        horizontal=True,
        key="audit_attr_radio",
    )

    selected_audit = bundle["audits"][attr]
    base = selected_audit["baseline"]
    rw = selected_audit["reweighed"]
    comp = compare_audits(base, rw)
    deltas = comp["deltas"]

    if selected_audit["is_secondary"]:
        st.info(
            f"**Audit Sekunder (Read-Only):** Pembobotan Reweighing pada model mitigasi dihitung dan dioptimalkan "
            f"khusus untuk atribut **Gender**, bukan untuk atribut **{attr}**. Hasil di bawah memperlihatkan "
            "dampak tidak langsung model yang sama pada subkelompok sekunder ini."
        )

    st.markdown("#### Perbandingan Kinerja Model dan Metrik Keadilan")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(
        "Accuracy",
        f"{_fmt_metric(base['overall']['accuracy'])} → {_fmt_metric(rw['overall']['accuracy'])}",
        _fmt_delta(deltas["accuracy"]),
        delta_color="off",
    )
    k2.metric(
        "Balanced Accuracy",
        f"{_fmt_metric(base['overall']['balanced_accuracy'])} → {_fmt_metric(rw['overall']['balanced_accuracy'])}",
        _fmt_delta(deltas["balanced_accuracy"]),
        delta_color="off",
    )
    k3.metric(
        f"DPD ({attr})",
        f"{_fmt_metric(base['fairness']['demographic_parity_difference'])} → {_fmt_metric(rw['fairness']['demographic_parity_difference'])}",
        _fmt_delta(deltas["demographic_parity_difference"]),
        delta_color="off",
    )
    k4.metric(
        f"EOD ({attr})",
        f"{_fmt_metric(base['fairness']['equalized_odds_difference'])} → {_fmt_metric(rw['fairness']['equalized_odds_difference'])}",
        _fmt_delta(deltas["equalized_odds_difference"]),
        delta_color="off",
    )

    tradeoff_rows = [
        {"Metrik": "Accuracy", "Model": "Baseline", "Nilai": base["overall"]["accuracy"]},
        {"Metrik": "Accuracy", "Model": "Reweighing", "Nilai": rw["overall"]["accuracy"]},
        {"Metrik": "Balanced Accuracy", "Model": "Baseline", "Nilai": base["overall"]["balanced_accuracy"]},
        {"Metrik": "Balanced Accuracy", "Model": "Reweighing", "Nilai": rw["overall"]["balanced_accuracy"]},
        {"Metrik": "Recall", "Model": "Baseline", "Nilai": base["overall"]["recall"]},
        {"Metrik": "Recall", "Model": "Reweighing", "Nilai": rw["overall"]["recall"]},
        {"Metrik": "DPD", "Model": "Baseline", "Nilai": base["fairness"]["demographic_parity_difference"]},
        {"Metrik": "DPD", "Model": "Reweighing", "Nilai": rw["fairness"]["demographic_parity_difference"]},
        {"Metrik": "EOD", "Model": "Baseline", "Nilai": base["fairness"]["equalized_odds_difference"]},
        {"Metrik": "EOD", "Model": "Reweighing", "Nilai": rw["fairness"]["equalized_odds_difference"]},
    ]
    tradeoff_df = pd.DataFrame([r for r in tradeoff_rows if r["Nilai"] is not None])

    c_chart, c_sub = st.columns([1.05, 1.25])
    with c_chart:
        fig_trade = px.bar(
            tradeoff_df,
            x="Metrik",
            y="Nilai",
            color="Model",
            barmode="group",
            text_auto=".4f",
            color_discrete_map={"Baseline": COLOR_BASELINE, "Reweighing": COLOR_MITIGATED},
            title=f"Trade-off Kinerja vs. Disparitas ({attr})",
        )
        fig_trade.update_traces(textposition="outside")
        fig_trade.update_yaxes(range=[0, 0.92])
        fig_trade.update_xaxes(title="")
        _style_editorial_figure(fig_trade, height=380)
        st.plotly_chart(fig_trade, use_container_width=True)

    with c_sub:
        sub_rows = []
        for model_name, res in [("Baseline", base), ("Reweighing", rw)]:
            for grp, vals in res["by_group"].items():
                for metric_key, metric_label in [
                    ("selection_rate", "Selection Rate"),
                    ("tpr", "TPR (Recall)"),
                    ("fpr", "FPR"),
                    ("fnr", "FNR"),
                ]:
                    if vals[metric_key] is not None:
                        sub_rows.append(
                            {
                                "Subkelompok": grp,
                                "Model": model_name,
                                "Metrik": metric_label,
                                "Nilai": vals[metric_key],
                            }
                        )
        fig_sub = px.bar(
            pd.DataFrame(sub_rows),
            x="Metrik",
            y="Nilai",
            color="Model",
            facet_col="Subkelompok",
            barmode="group",
            text_auto=".3f",
            color_discrete_map={"Baseline": COLOR_BASELINE, "Reweighing": COLOR_MITIGATED},
            title=f"Rincian Kinerja per Subkelompok ({attr})",
        )
        fig_sub.update_yaxes(range=[0, 1.08])
        _style_editorial_figure(fig_sub, height=380)
        st.plotly_chart(fig_sub, use_container_width=True)

    if comp["leveling_down_detected"]:
        ld = comp["leveling_down_details"]
        st.warning(
            f"**Analisis Efek Leveling-Down ({attr}):** Penurunan DPD/EOD tidak berarti hasil otomatis lebih adil secara substantif. "
            f"Pada audit ini, TPR `{ld['highest_tpr_group']}` turun (`{ld['highest_tpr_before']:.4f}` → `{ld['highest_tpr_after']:.4f}`) "
            f"sementara TPR `{ld['lowest_tpr_group']}` tetap (`{ld['lowest_tpr_before']:.4f}` → `{ld['lowest_tpr_after']:.4f}`)."
        )

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)
    st.markdown(f"#### Tabel Hasil Subkelompok ({attr})")
    t1, t2 = st.columns(2)
    with t1:
        st.markdown("**Baseline (Tanpa Reweighing)**")
        df_b = subgroup_dict_to_dataframe(base["by_group"])
        st.dataframe(df_b.fillna("Tidak terdefinisi"), use_container_width=True, hide_index=True)
    with t2:
        st.markdown("**Mitigasi (Reweighing pada Data Latih)**")
        df_r = subgroup_dict_to_dataframe(rw["by_group"])
        st.dataframe(df_r.fillna("Tidak terdefinisi"), use_container_width=True, hide_index=True)

    with st.expander("Lihat Bobot Pelatihan Kamiran & Calders Reweighing (dihitung dari data latih saja)"):
        rw_res = bundle["reweighing"]
        rw_tbl = pd.DataFrame(
            [
                {
                    "Sel (Gender, Scholarship holder)": k,
                    "Jumlah Data Latih": rw_res.cell_counts[k],
                    "Bobot W(a, y)": round(v, 6),
                }
                for k, v in rw_res.cell_weights.items()
            ]
        )
        st.dataframe(rw_tbl, use_container_width=True, hide_index=True)
        st.caption(f"Rata-rata bobot pelatihan: {rw_res.mean_weight:.6f} (invarian teoretis = 1,0).")


def _render_tab_etika(bundle: dict[str, Any]) -> None:
    _render_section_header(
        "05 — ETIKA ISLAM DAN BATASAN METODOLOGIS",
        "Refleksi normatif atas temuan empiris.",
        "Observasi dan peringatan di bawah ini dihitung secara dinamis dari metrik aktual model menggunakan "
        "<strong>ambang heuristik demonstrasi</strong>—bukan ketentuan hukum syariah dan bukan sertifikasi kepatuhan.",
    )

    st.info(
        "**Penegasan Non-Sertifikasi:** Ambang heuristik demonstrasi yang dipakai untuk memicu peringatan "
        f"(Recall < {HEURISTIC_LOW_RECALL:.2f}, FNR > {HEURISTIC_HIGH_FNR:.2f}, Balanced Accuracy < {HEURISTIC_LOW_BAL_ACC:.2f}, "
        f"disparitas > {HEURISTIC_DISPARITY_ALERT:.2f}) **bukan ketentuan syariah** dan AdilAI **tidak memberikan "
        "skor atau sertifikasi kepatuhan syariah**."
    )

    audit_choice = st.selectbox(
        "Tinjau observasi etika berdasarkan hasil audit:",
        ["Gender", "Displaced", "Age Group"],
        key="ethics_attr_select",
    )
    selected_audit = bundle["audits"][audit_choice]
    observations = generate_ethical_observations(
        selected_audit["baseline"],
        selected_audit["reweighed"],
        sensitive_name=audit_choice,
        is_secondary=selected_audit["is_secondary"],
    )

    st.markdown("#### Observasi & Peringatan Etika Berbasis Metrik Aktual")
    for obs in observations:
        body = f"**[{obs.principle}] {obs.title}**\n\n{obs.message}\n\n*Bukti terukur:* `{obs.evidence}`"
        if obs.severity == "warning":
            st.warning(body)
        elif obs.severity == "caution":
            st.error(body)
        else:
            st.info(body)

    st.markdown("<hr class='adilai-rule'/>", unsafe_allow_html=True)
    st.markdown("#### Rujukan Prinsip Etika Islam yang Terverifikasi")
    st.table(pd.DataFrame(VERIFIED_ISLAMIC_REFERENCES))

    st.markdown("#### Batasan Metodologis Utama")
    st.markdown(
        """
        1. **Status Historis ≠ Kelayakan Objektif:** Label `Scholarship holder` merekam riwayat penerimaan beasiswa, bukan verifikasi kelayakan kebutuhan/prestasi sebenarnya.
        2. **Penjelasan Ketiadaan Pendapatan & Proksi Bersifat Hipotetis:** Ketiadaan data pendapatan rumah tangga dapat berkontribusi pada rendahnya recall, dan jurusan (`Course`) atau pekerjaan orang tua dapat bertindak sebagai proksi `Gender`, namun kedua mekanisme kausal tersebut belum dibuktikan secara empiris di sini.
        3. **Ketidakpastian Urutan Waktu Fitur (*Feature Timing*):** Fitur pasca-semester telah dihapus, tetapi waktu pasti pengisian seluruh atribut pendaftaran relatif terhadap keputusan beasiswa tidak sepenuhnya terdokumentasi.
        4. **Cakupan Deskriptif:** Ukuran subkelompok pada uji (`n=885`) memadai untuk audit deskriptif, bukan untuk menyimpulkan stabilitas statistik jangka panjang ataupun membuktikan diskriminasi hukum.
        5. **DPD/EOD Lebih Kecil ≠ Keadilan Substantif:** Penurunan disparitas dapat terjadi melalui efek *leveling down* (menurunkan TPR kelompok mayoritas tanpa membantu kelompok minoritas).
        """
    )

    md_report = build_markdown_audit_report(
        selected_audit["baseline"],
        selected_audit["reweighed"],
        sensitive_name=audit_choice,
        observations=observations,
    )
    st.download_button(
        label="Unduh Ringkasan Audit (Markdown)",
        data=md_report,
        file_name=f"adilai_audit_{audit_choice.lower().replace(' ', '_')}.md",
        mime="text/markdown",
    )


def main() -> None:
    _inject_editorial_styles()
    _render_header()

    try:
        bundle = run_audit_pipeline()
    except DatasetValidationError as exc:
        st.error(f"Kesalahan validasi dataset: {exc}")
        st.stop()
    except ModelTrainingError as exc:
        st.error(f"Kesalahan pelatihan model: {exc}")
        st.stop()
    except Exception as exc:
        st.error(f"Terjadi kesalahan tak terduga saat memuat AdilAI: {exc}")
        st.stop()

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Ringkasan",
            "Eksplorasi Dataset",
            "Evaluasi Model",
            "Audit dan Mitigasi Bias",
            "Etika Islam dan Batasan Metodologis",
        ]
    )

    with tab1:
        _render_tab_ringkasan(bundle)
    with tab2:
        _render_tab_eksplorasi(bundle)
    with tab3:
        _render_tab_evaluasi_baseline(bundle)
    with tab4:
        _render_tab_audit_mitigasi(bundle)
    with tab5:
        _render_tab_etika(bundle)


if __name__ == "__main__":
    main()
