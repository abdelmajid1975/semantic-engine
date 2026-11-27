# Dual Semantic Generation Model Engine (v5 — 28 Symbols)
# محرك التوليد الدلالي المزدوج (الإصدار الخامس — 28 رمزاً)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/Python-3.7%2B-green.svg)](https://www.python.org/)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-0284c7.svg)](https://abdelmajid1975.github.io/dual-semantic-engine/)
[![Model Version](https://img.shields.io/badge/Model-v5.0%20(28%20Symbols)-orange.svg)](https://github.com/abdelmajid1975/dual-semantic-engine)

A bilingual (English / Arabic) computational linguistics engine implementing the **Dual Semantic Generation Model (Visual–Phonetic) for Triliteral Roots (v5)**. It decomposes Semitic and Arabic triliteral roots into non-commutative geometric equations across **28 symbols** (22 foundational Semitic pictographs + 6 phonetic-visual modulated derivatives).

محرك حوسبي مزدوج اللغة (عربي / إنجليزي) يطبّق **نموذج التوليد الدلالي المزدوج (البصري - الصوتي) للجذور الثلاثية (الإصدار الخامس)**. يقوم المحرك بتفكيك الجذور الثلاثية إلى معادلات هندسية غير تبادلية عبر **28 رمزاً** (22 رمزاً سامياً أساسياً + 6 رموز محوّرة للروادف العربية).

---

## 🌐 Live Interactive Web App | التشغيل المباشر عبر المتصفح
Try the engine directly in your browser with instant `EN / AR / BOTH` language switching:
👉 **[https://abdelmajid1975.github.io/dual-semantic-engine/](https://abdelmajid1975.github.io/dual-semantic-engine/)**

---

## 📐 Governing Mathematical Equation | المعادلة الرياضية الحاكمة

$$W = f\left( X_{\text{Cause}} \oplus Y_{\text{Mechanism}} \oplus [\alpha \cdot Z_{\text{Outcome}}] \right)$$

* **$X$ (Position 1 — Agent):** Initial energy burst or spatial origin.
* **$Y$ (Position 2 — Mechanism):** Method of processing matter or directing motion.
* **$Z$ (Position 3 — Outcome):** Final stabilized form of the event.
* **$\alpha$ (Physical Transformation Coefficient):** Controls openness ($+1$), confinement ($-1$), thermal friction ($0$), or barrier rupture ($B'$).
* **$\mu$ (Phonetic-Visual Modulation Operator):** Derives the 6 dotted Arabic consonants (`ث، خ، ذ، ض، ظ، غ`) from their base pictographs.

---

## 📂 Repository Structure | هيكلية المستودع

| File | Description (EN) | الوصف (AR) |
| :--- | :--- | :--- |
| `semantic_engine.py` | Zero-dependency Python CLI & interactive bilingual engine | المحرك البرمجي بلغة بايثون (يعمل بدون مكتبات خارجية) |
| `index.html` | Standalone interactive web interface for GitHub Pages | واجهة الويب التفاعلية الجاهزة للنشر المباشر |
| `README.md` | Bilingual project documentation & usage guide | الدليل التعريفي للمشروع وطريقة الاستخدام |
| `LICENSE` | Open-source MIT License | رخصة الاستخدام مفتوحة المصدر |
| `CITATION.cff` | Automated GitHub academic citation metadata | ملف الاستشهاد الأكاديمي التلقائي |

---

## 🚀 Quick Start (Python) | التشغيل السريع عبر بايثون

```bash
git clone https://github.com/abdelmajid1975/dual-semantic-engine.git
cd dual-semantic-engine

# Interactive mode / الوضع التفاعلي
python semantic_engine.py

# Direct CLI analysis / التحليل المباشر عبر سطر الأوامر
python semantic_engine.py --root "kh-l-q" --lang BOTH
python semantic_engine.py --root "غفر" --lang EN
```

---

## 📖 Academic Citation | الاستشهاد الأكاديمي

If you use this theoretical framework or software in your research, please cite it as:

> **Harraf, Abdelmajid (2026).** *Dual Semantic Generation Model (Visual–Phonetic) for Triliteral Roots: Theoretical Framework and Bilingual Computational Engine (v5.0).* GitHub Repository: https://github.com/abdelmajid1975/dual-semantic-engine

```bibtex
@software{harraf2026dualsemantic,
  author       = {Harraf, Abdelmajid},
  title        = {Dual Semantic Generation Model (Visual-Phonetic) for Triliteral Roots: Bilingual Computational Engine},
  version      = {5.0.0},
  year         = {2026},
  publisher    = {GitHub},
  url          = {https://github.com/abdelmajid1975/dual-semantic-engine}
}
```

## 📄 License | الرخصة
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
