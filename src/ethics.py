"""Metric-driven Islamic ethical observations, non-certification guardrails, and verified citations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from src.fairness import compare_audits

# Heuristic demonstration thresholds ONLY — NOT religious requirements or Sharia certification.
HEURISTIC_LOW_RECALL = 0.50
HEURISTIC_HIGH_FNR = 0.50
HEURISTIC_LOW_BAL_ACC = 0.65
HEURISTIC_DISPARITY_ALERT = 0.10


@dataclass(frozen=True)
class EthicalObservation:
    """Structured metric-driven ethical reflection or warning."""

    principle: str
    severity: str  # "warning", "info", "caution"
    title: str
    message: str
    evidence: str


VERIFIED_ISLAMIC_REFERENCES: list[dict[str, str]] = [
    {
        "Prinsip": "Al-'Adl (Keadilan)",
        "Sumber Primer": "QS. An-Nahl (16:90), QS. An-Nisa (4:135), QS. Al-Ma'idah (5:8)",
        "Makna & Relevansi Sistem": (
            "Perintah menegakkan keadilan secara objektif tanpa memihak. "
            "Dioperasionalkan lewat audit perbandingan disparitas antar-kelompok (DPD dan EOD), "
            "sambil menyadari bahwa angka metrik yang lebih kecil belum otomatis berarti adil secara substantif."
        ),
        "Tautan / Rujukan": "https://quran.com/16/90 | https://quran.com/4/135 | https://quran.com/5/8",
    },
    {
        "Prinsip": "Al-Musawah (Kesetaraan Martabat Manusia)",
        "Sumber Primer": "QS. Al-Hujurat (49:13); HR. Muslim no. 2564c",
        "Makna & Relevansi Sistem": (
            "Manusia setara di sisi Allah kecuali ketakwaan, dan Allah tidak memandang rupa lahiriah maupun harta. "
            "Diwujudkan melalui transparansi kinerja model per subkelompok (Gender, serta audit sekunder Displaced & Age Group)."
        ),
        "Tautan / Rujukan": "https://quran.com/49/13 | https://sunnah.com/muslim:2564c",
    },
    {
        "Prinsip": "Hifz al-Mal (Penjagaan & Sirkulasi Harta yang Adil)",
        "Sumber Primer": "QS. Al-Hashr (59:7); Maqashid Syariah (Al-Ghazali, Al-Mustasfa; Al-Shatibi, Al-Muwafaqat)",
        "Makna & Relevansi Sistem": (
            "Harta/bantuan pendidikan tidak boleh berputar secara timpang dan harus dikelola untuk kemaslahatan. "
            "Menghubungkan analisis False Negative (potensi terlewatnya penerima historis) dengan akses dukungan finansial pendidikan."
        ),
        "Tautan / Rujukan": "https://quran.com/59/7",
    },
    {
        "Prinsip": "Pencegahan Bahaya (La Dharar wa la Dhirar)",
        "Sumber Primer": (
            "Hadis ke-32 Al-Arba'in an-Nawawiyyah ('La darar wa la dirar'); "
            "Kaidah Fikih: Al-dhararu yuzal (Majallat Pasal 20) & Dar' al-mafasid muqaddam 'ala jalb al-mashalih"
        ),
        "Makna & Relevansi Sistem": (
            "Melarang menimbulkan bahaya serta memprioritaskan pencegahan mudarat di atas raihan manfaat. "
            "Mendasari peringatan otomatis ketika recall rendah, FNR tinggi, atau mitigasi memicu efek leveling-down."
        ),
        "Tautan / Rujukan": "https://sunnah.com/nawawi40:32",
    },
    {
        "Prinsip": "Amanah & Al-Shidq (Kejujuran Ilmiah)",
        "Sumber Primer": "QS. An-Nisa (4:58); Panduan Tugas Besar ICT & Islam (Bab 7.1)",
        "Makna & Relevansi Sistem": (
            "Menunaikan amanah dan menyampaikan kebenaran secara jujur: melaporkan metrik yang tidak menguntungkan, "
            "keterbatasan fitur pendapatan, ketiadaan sertifikasi syariah numerik, serta status historis label secara apa adanya."
        ),
        "Tautan / Rujukan": "https://quran.com/4/58",
    },
]


def _fmt_opt(val: float | None) -> str:
    return "Tidak terdefinisi" if val is None else f"{val:.4f}"


def generate_ethical_observations(
    baseline_eval: dict[str, Any],
    mitigated_eval: dict[str, Any],
    sensitive_name: str = "Gender",
    is_secondary: bool = False,
) -> list[EthicalObservation]:
    """
    Generate metric-driven ethical observations and harm warnings from actual audit outputs.
    Note: No numerical score or Sharia compliance certification is produced.
    """
    observations: list[EthicalObservation] = []
    comparison = compare_audits(baseline_eval, mitigated_eval)
    deltas = comparison["deltas"]

    b_ov = baseline_eval["overall"]
    m_ov = mitigated_eval["overall"]
    b_fa = baseline_eval["fairness"]
    m_fa = mitigated_eval["fairness"]

    # 1. Al-'Adl: Comparative fairness audit
    b_dpd = b_fa["demographic_parity_difference"]
    m_dpd = m_fa["demographic_parity_difference"]
    b_eod = b_fa["equalized_odds_difference"]
    m_eod = m_fa["equalized_odds_difference"]

    high_residual = (
        (m_dpd is not None and m_dpd > HEURISTIC_DISPARITY_ALERT)
        or (m_eod is not None and m_eod > HEURISTIC_DISPARITY_ALERT)
    )
    observations.append(
        EthicalObservation(
            principle="Al-'Adl (Keadilan Komparatif)",
            severity="warning" if high_residual else "info",
            title=(
                f"Disparitas Residual Masih Melampaui Ambang Heuristik ({sensitive_name})"
                if high_residual
                else f"Perbandingan Disparitas Baseline vs. Reweighing ({sensitive_name})"
            ),
            message=(
                "Audit komparatif memperlihatkan perubahan kesenjangan antar-kelompok pada model. "
                + (
                    "Namun, disparitas pasca-mitigasi masih melampaui ambang heuristik demonstrasi (0,10). "
                    if high_residual
                    else ""
                )
                + "Penurunan nilai DPD atau EOD tidak boleh disamakan dengan keadilan substantif maupun "
                "dijadikan sertifikasi kepatuhan syariah."
            ),
            evidence=(
                f"DPD: {_fmt_opt(b_dpd)} -> {_fmt_opt(m_dpd)} | "
                f"EOD: {_fmt_opt(b_eod)} -> {_fmt_opt(m_eod)}"
            ),
        )
    )

    # 2. Al-Musawah: Subgroup visibility & leveling-down / secondary audit context
    if comparison["leveling_down_detected"]:
        ld = comparison["leveling_down_details"]
        observations.append(
            EthicalObservation(
                principle="Al-Musawah (Kesetaraan & Efek Leveling-Down)",
                severity="warning",
                title="Terdeteksi Efek Leveling-Down pada Kinerja Subkelompok",
                message=(
                    f"Penurunan disparitas setelah Reweighing terjadi terutama karena penurunan TPR pada "
                    f"subkelompok '{ld['highest_tpr_group']}' ({ld['highest_tpr_before']:.4f} -> "
                    f"{ld['highest_tpr_after']:.4f}), sementara TPR subkelompok '{ld['lowest_tpr_group']}' "
                    f"tidak meningkat ({ld['lowest_tpr_before']:.4f} -> {ld['lowest_tpr_after']:.4f}). "
                    "Kesenjangan metrik menyempit bukan karena perbaikan TPR pada kelompok dengan laju deteksi lebih rendah, "
                    "melainkan karena penurunan TPR pada kelompok yang semula lebih tinggi."
                ),
                evidence=(
                    f"{ld['highest_tpr_group']} TPR: {ld['highest_tpr_before']:.4f}->{ld['highest_tpr_after']:.4f} | "
                    f"{ld['lowest_tpr_group']} TPR: {ld['lowest_tpr_before']:.4f}->{ld['lowest_tpr_after']:.4f}"
                ),
            )
        )
    else:
        observations.append(
            EthicalObservation(
                principle="Al-Musawah (Visibilitas Subkelompok)",
                severity="info",
                title=f"Evaluasi Transparan Subkelompok ({sensitive_name})",
                message=(
                    "Penghapusan atribut sensitif dari fitur input belum tentu menghapus disparitas pada hasil prediksi. "
                    "Hubungan proksi tidak langsung melalui fitur lain (seperti program studi atau latar belakang orang tua) "
                    "masuk akal secara konseptual, meskipun mekanisme kausal spesifik belum dibuktikan secara empiris."
                ),
                evidence=f"Subkelompok dievaluasi: {', '.join(mitigated_eval['by_group'].keys())}",
            )
        )

    if is_secondary:
        observations.append(
            EthicalObservation(
                principle="Al-Musawah & Amanah (Konteks Audit Sekunder)",
                severity="caution",
                title=f"Mitigasi Dioptimalkan untuk Gender, Bukan '{sensitive_name}'",
                message=(
                    f"Pembobotan Reweighing dihitung berdasarkan pasangan (Gender, Scholarship holder) pada data latih. "
                    f"Hasil pada '{sensitive_name}' bersifat observasional (read-only) untuk melihat dampak lintas-subkelompok."
                ),
                evidence=f"Atribut sekunder: {sensitive_name}",
            )
        )

    # 3. Prevention of Harm (La Dharar wa la Dhirar): Recall, Balanced Accuracy, High FNR
    rec_base = b_ov["recall"]
    rec_mit = m_ov["recall"]
    bal_mit = m_ov["balanced_accuracy"]
    recall_drop = deltas["recall"] is not None and deltas["recall"] < -1e-6

    high_fnr_groups = [
        f"{grp} (FNR={vals['fnr']:.4f})"
        for grp, vals in mitigated_eval["by_group"].items()
        if vals["fnr"] is not None and vals["fnr"] > HEURISTIC_HIGH_FNR
    ]

    low_reliability = (
        (rec_mit is not None and rec_mit < HEURISTIC_LOW_RECALL)
        or (bal_mit is not None and bal_mit < HEURISTIC_LOW_BAL_ACC)
        or bool(high_fnr_groups)
    )

    if low_reliability or recall_drop:
        observations.append(
            EthicalObservation(
                principle="La Dharar wa la Dhirar (Pencegahan Bahaya)",
                severity="warning",
                title="Peringatan Risiko Bahaya: Recall Rendah & False Negative Tinggi",
                message=(
                    "Model menunjukkan tingkat False Negative tinggi terhadap label penerima historis dan Balanced Accuracy rendah. "
                    "Jika dipakai sebagai penentu otomatis, sistem ini berisiko menimbulkan mudarat berupa prediksi penolakan keliru, "
                    "meskipun label 'Scholarship holder' sendiri merupakan status historis dan bukan kelayakan objektif yang terverifikasi. "
                    + (
                        "Selain itu, mitigasi Reweighing turut menurunkan Recall keseluruhan."
                        if recall_drop
                        else ""
                    )
                ),
                evidence=(
                    f"Recall: {_fmt_opt(rec_base)} -> {_fmt_opt(rec_mit)} | "
                    f"BalAcc: {_fmt_opt(b_ov['balanced_accuracy'])} -> {_fmt_opt(bal_mit)} | "
                    f"FNR > {HEURISTIC_HIGH_FNR:.2f}: {', '.join(high_fnr_groups) if high_fnr_groups else 'Tidak ada'}"
                ),
            )
        )

    # 4. Hifz al-Mal: Equitable access reflection
    fn_base = b_ov["confusion_matrix"]["fn"]
    fn_mit = m_ov["confusion_matrix"]["fn"]
    observations.append(
        EthicalObservation(
            principle="Hifz al-Mal (Akses Dukungan Finansial Pendidikan)",
            severity="caution" if fn_mit > fn_base else "info",
            title="Refleksi Dampak False Negative terhadap Akses Dukungan Pendidikan",
            message=(
                "Dalam refleksi akses dukungan finansial pendidikan, False Negative terukur (Baseline = "
                f"{fn_base}, Reweighed = {fn_mit}) menggambarkan mahasiswa berstatus penerima historis yang diprediksi "
                "negatif oleh model. Label ini tetap merepresentasikan status historis—bukan kelayakan objektif—namun "
                "peningkatan False Negative pasca-mitigasi menjadi catatan kritis agar penyempitan metrik keadilan "
                "tidak dicapai dengan menurunkan cakupan prediksi positif secara menyeluruh."
            ),
            evidence=f"False Negatives (Test Set): Baseline = {fn_base} | Reweighed = {fn_mit}",
        )
    )

    # 5. Amanah & Al-Shidq: Provenance, historical label caveat, non-causal honesty
    observations.append(
        EthicalObservation(
            principle="Amanah & Al-Shidq (Kejujuran Metodologis)",
            severity="info",
            title="Batasan Label Historis, Kausalitas, dan Ketidakpastian Fitur",
            message=(
                "Kolom 'Scholarship holder' adalah status penerima beasiswa historis, bukan kelayakan yang "
                "terverifikasi secara objektif. Dataset UCI #697 tidak memuat pendapatan rumah tangga numerik—yang "
                "dapat berkontribusi pada rendahnya daya prediksi, meski penjelasan kausal tersebut belum diuji secara empiris. "
                "Waktu pencatatan tepat setiap fitur pra-pendaftaran relatif terhadap penetapan beasiswa juga tidak sepenuhnya "
                "terverifikasi, dan ukuran subkelompok hanya mendukung analisis deskriptif, bukan stabilitas inferensial."
            ),
            evidence="Sumber: UCI #697 (CC BY 4.0, n=4.424; uji n=885, stratified split seed=42)",
        )
    )

    return observations


def build_markdown_audit_report(
    baseline_eval: dict[str, Any],
    mitigated_eval: dict[str, Any],
    sensitive_name: str,
    observations: list[EthicalObservation],
) -> str:
    """Render a concise Markdown summary of live audit results and ethical warnings."""
    b_ov = baseline_eval["overall"]
    m_ov = mitigated_eval["overall"]
    b_fa = baseline_eval["fairness"]
    m_fa = mitigated_eval["fairness"]

    lines = [
        "# Laporan Ringkas Audit Bias — AdilAI",
        "",
        "> **Catatan Penting:** Purwarupa edukatif untuk audit pola alokasi beasiswa historis (`Scholarship holder` pada UCI #697). Bukan penentu kelayakan beasiswa otomatis, bukan bukti diskriminasi hukum, dan bukan sertifikasi kepatuhan syariah.",
        "",
        f"## Ringkasan Metrik (Atribut Audit: `{sensitive_name}`)",
        "",
        "| Metrik | Baseline (LogReg) | Mitigasi (Reweighing) |",
        "| :--- | :---: | :---: |",
        f"| Accuracy | {_fmt_opt(b_ov['accuracy'])} | {_fmt_opt(m_ov['accuracy'])} |",
        f"| Balanced Accuracy | {_fmt_opt(b_ov['balanced_accuracy'])} | {_fmt_opt(m_ov['balanced_accuracy'])} |",
        f"| Recall | {_fmt_opt(b_ov['recall'])} | {_fmt_opt(m_ov['recall'])} |",
        f"| Precision | {_fmt_opt(b_ov['precision'])} | {_fmt_opt(m_ov['precision'])} |",
        f"| Demographic Parity Difference (DPD) | {_fmt_opt(b_fa['demographic_parity_difference'])} | {_fmt_opt(m_fa['demographic_parity_difference'])} |",
        f"| Equalized Odds Difference (EOD) | {_fmt_opt(b_fa['equalized_odds_difference'])} | {_fmt_opt(m_fa['equalized_odds_difference'])} |",
        "",
        "## Observasi & Peringatan Etika Islam (Heuristik Demonstrasi)",
        "",
    ]
    for obs in observations:
        lines.append(f"- **[{obs.principle}] {obs.title}**: {obs.message} *(Bukti: {obs.evidence})*")
    lines.append("")
    return "\n".join(lines)
