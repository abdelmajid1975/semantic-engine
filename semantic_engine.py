#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dual Semantic Generation Model Engine (v5 - 28 Symbols) - Bilingual (AR / EN)
محرك التوليد الدلالي المزدوج (الإصدار الخامس - 28 رمزاً) - مزدوج اللغة (عربي / إنجليزي)
Author: Abdelmajid Harraf
License: MIT
"""

import argparse
import sys

MATRIX_28 = {
    'ا': {'en': 'ʾ (Alif)',  'sym': 'Ao',  'const_ar': 'القوة الأولية',            'const_en': 'Primary Force',
          'X_ar': 'انفجار طاقي / تأسيس',      'X_en': 'Energy burst / initiation',
          'Y_ar': 'امتداد عمودي / توكيد',       'Y_en': 'Vertical extension / emphasis',
          'Z_ar': 'ثبات مطلق / انتهاء',        'Z_en': 'Absolute stability / termination'},
    'أ': {'en': 'ʾ (Alif)',  'sym': 'Ao',  'const_ar': 'القوة الأولية',            'const_en': 'Primary Force',
          'X_ar': 'انفجار طاقي / تأسيس',      'X_en': 'Energy burst / initiation',
          'Y_ar': 'امتداد عمودي / توكيد',       'Y_en': 'Vertical extension / emphasis',
          'Z_ar': 'ثبات مطلق / انتهاء',        'Z_en': 'Absolute stability / termination'},
    'ب': {'en': 'b (Bāʾ)',   'sym': 'C',   'const_ar': 'الاحتواء',                 'const_en': 'Containment',
          'X_ar': 'تأسيس وعاء أو قاعدة',       'X_en': 'Founding a vessel / base',
          'Y_ar': 'حصر داخلي',                 'Y_en': 'Internal confinement',
          'Z_ar': 'استقرار وامتلاء',           'Z_en': 'Stability and fullness'},
    'ج': {'en': 'j (Jīm)',   'sym': 'Jg',  'const_ar': 'الارتفاع والتجميع',        'const_en': 'Elevation & Gathering',
          'X_ar': 'إطلاق حركة صاعدة',         'X_en': 'Launching upward motion',
          'Y_ar': 'تراكم ورفع الكتلة',         'Y_en': 'Accumulation and mass elevation',
          'Z_ar': 'علوّ وتجمع كلي',            'Z_en': 'Height and total gathering'},
    'د': {'en': 'd (Dāl)',   'sym': 'Dt',  'const_ar': 'العبور والتحول',           'const_en': 'Passage & Transformation',
          'X_ar': 'فتح مدخل / انتقال',        'X_en': 'Opening an entrance / transition',
          'Y_ar': 'اجتياز وتغير الحالة',       'Y_en': 'Crossing and state change',
          'Z_ar': 'وصول ونفاذ جديد',           'Z_en': 'Arrival and new penetration'},
    'ه': {'en': 'h (Hāʾ)',   'sym': 'He',  'const_ar': 'التخلخل والتبدد',          'const_en': 'Rarefaction & Dissipation',
          'X_ar': 'انبعاث حيوي / اندفاع',     'X_en': 'Vital emission / rush',
          'Y_ar': 'توسع تدريجي وتفريغ',        'Y_en': 'Gradual expansion and emptying',
          'Z_ar': 'خفة وتلاشٍ في الفضاء',      'Z_en': 'Lightness and dissolution in space'},
    'و': {'en': 'w (Wāw)',   'sym': 'Wc',  'const_ar': 'الربط المرن',              'const_en': 'Flexible Binding',
          'X_ar': 'وصل طرفين / علاقة',        'X_en': 'Connecting two ends / relation',
          'Y_ar': 'تدوير وتوسط وتليين',        'Y_en': 'Rotation, mediation, and softening',
          'Z_ar': 'تماسك مستمر والتفاف',       'Z_en': 'Continuous cohesion and coiling'},
    'ز': {'en': 'z (Zāy)',   'sym': 'Zv',  'const_ar': 'القطع والاهتزاز',          'const_en': 'Severing & Vibration',
          'X_ar': 'قطع حاد / دفع سريع',       'X_en': 'Sharp cut / rapid push',
          'Y_ar': 'تذبذب وانزلاق',             'Y_en': 'Oscillation and sliding',
          'Z_ar': 'انفصال تام وتحرر',          'Z_en': 'Complete separation and release'},
    'ح': {'en': 'ḥ (Ḥāʾ)',   'sym': 'B',   'const_ar': 'الحاجز والعزل',            'const_en': 'Boundary & Isolation',
          'X_ar': 'وضع حاجز / عزل',           'X_en': 'Placing a barrier / isolation',
          'Y_ar': 'تقييد الحركة / ترشيح',      'Y_en': 'Restricting motion / filtration',
          'Z_ar': 'إحاطة وحماية',             'Z_en': 'Enclosure and protection'},
    'ط': {'en': 'ṭ (Ṭāʾ)',   'sym': 'Tp',  'const_ar': 'الدوران والإحاطة',         'const_en': 'Rotation & Surrounding',
          'X_ar': 'حركة دائرية / انتشار',     'X_en': 'Circular motion / spreading',
          'Y_ar': 'لفّ وطيّ واحتواء كامل',     'Y_en': 'Wrapping, folding, and encapsulation',
          'Z_ar': 'إحاطة تامة واستدارة',       'Z_en': 'Complete surrounding and roundness'},
    'ي': {'en': 'y (Yāʾ)',   'sym': 'Yd',  'const_ar': 'التوجيه الدقيق',           'const_en': 'Precise Direction',
          'X_ar': 'توجيه الطاقة / حيازة',      'X_en': 'Directing energy / possession',
          'Y_ar': 'امتداد أفقي وتخصيص',       'Y_en': 'Horizontal extension and specialization',
          'Z_ar': 'نسبة وبلوغ الهدف',          'Z_en': 'Attribution and reaching the goal'},
    'ك': {'en': 'k (Kāf)',   'sym': 'Ak',  'const_ar': 'التشكيل والفعل',           'const_en': 'Shaping & Action',
          'X_ar': 'ممارسة فعل مادي',          'X_en': 'Exercising physical action',
          'Y_ar': 'إمساك وتغطية وتشكيل',       'Y_en': 'Grasping, covering, and shaping',
          'Z_ar': 'إتمام وإحكام',             'Z_en': 'Completion and mastery'},
    'ل': {'en': 'l (Lām)',   'sym': 'L',   'const_ar': 'التوجيه والربط',           'const_en': 'Guidance & Linking',
          'X_ar': 'قيادة مسار نحو هدف',       'X_en': 'Leading a path toward a goal',
          'Y_ar': 'التفاف وربط الأطراف',       'Y_en': 'Wrapping around and connecting',
          'Z_ar': 'خضوع وبلوغ النهاية',        'Z_en': 'Submission and reaching the end'},
    'م': {'en': 'm (Mīm)',   'sym': 'F',   'const_ar': 'السيولة والمادة',          'const_en': 'Fluidity & Matter',
          'X_ar': 'تدفق وانبعاث مادي',        'X_en': 'Flow and material emission',
          'Y_ar': 'ذوبان وامتزاج',             'Y_en': 'Dissolution and blending',
          'Z_ar': 'تراكم وعمق',                'Z_en': 'Accumulation and depth'},
    'ن': {'en': 'n (Nūn)',   'sym': 'N',   'const_ar': 'التدفق الحركي',            'const_en': 'Kinetic Flow',
          'X_ar': 'اندفاع حيوي داخل وسط',     'X_en': 'Vital impulse within a medium',
          'Y_ar': 'تغلغل واختراق وتكاثر',      'Y_en': 'Permeation, penetration, and proliferation',
          'Z_ar': 'استقرار في العمق',          'Z_en': 'Stability in depth'},
    'س': {'en': 's (Sīn)',   'sym': 'S',   'const_ar': 'التثبيت والقطع',           'const_en': 'Fixation & Cutting',
          'X_ar': 'تثبيت / شق مسار',          'X_en': 'Fixing / carving a path',
          'Y_ar': 'تدرج وتمشيط وفصل',         'Y_en': 'Gradation, combing, and separating',
          'Z_ar': 'استقرار ونعومة',            'Z_en': 'Stability and smoothness'},
    'ع': {'en': 'ʿ (ʿAyn)',  'sym': 'Po',  'const_ar': 'الانبثاق والظهور',         'const_en': 'Emergence & Sprouting',
          'X_ar': 'تفجير منبع / تأسيس أصل',   'X_en': 'Bursting a source / founding an origin',
          'Y_ar': 'استخراج الخفي للظاهر',      'Y_en': 'Extracting the hidden to the apparent',
          'Z_ar': 'تحديد ووضوح تام',           'Z_en': 'Determination and full clarity'},
    'ف': {'en': 'f (Fāʾ)',   'sym': 'Fp',  'const_ar': 'الفتح والفصل',             'const_en': 'Opening & Separation',
          'X_ar': 'فتح فجوة / انفجار أولي',   'X_en': 'Opening a gap / primary explosion',
          'Y_ar': 'شقّ وفصل ونفخ',             'Y_en': 'Splitting, separating, and blowing',
          'Z_ar': 'انكشاف وانفصال',            'Z_en': 'Exposure and detachment'},
    'ص': {'en': 'ṣ (Ṣād)',   'sym': 'Sp',  'const_ar': 'الجذب والانتقاء',          'const_en': 'Attraction & Selection',
          'X_ar': 'تصويب دقيق / إمساك',       'X_en': 'Precise aiming / grasping',
          'Y_ar': 'تنقية وتصلب وضغط',          'Y_en': 'Purification, hardening, and compression',
          'Z_ar': 'صفاء ووضوح وظفر',           'Z_en': 'Purity, clarity, and triumph'},
    'ق': {'en': 'q (Qāf)',   'sym': 'Qc',  'const_ar': 'التركيز والعمق',           'const_en': 'Concentration & Depth',
          'X_ar': 'تجميع الطاقة في بؤرة',     'X_en': 'Gathering energy in a focus',
          'Y_ar': 'ضغط شديد وتثبيت',           'Y_en': 'Intense pressure and stabilization',
          'Z_ar': 'إحكام وعمق أقصى',           'Z_en': 'Mastery and ultimate depth'},
    'ر': {'en': 'r (Rāʾ)',   'sym': 'E',   'const_ar': 'الامتداد',                 'const_en': 'Extension',
          'X_ar': 'انطلاق من القمة',          'X_en': 'Launching from the summit',
          'Y_ar': 'تكرار وتتابع الحركة',       'Y_en': 'Repetition and succession of motion',
          'Z_ar': 'وصول وانتشار',             'Z_en': 'Reaching and spreading'},
    'ش': {'en': 'sh (Shīn)', 'sym': 'Sh',  'const_ar': 'التشتت والتفرع',           'const_en': 'Dispersion & Branching',
          'X_ar': 'تفتيت وبث الأشعة',          'X_en': 'Fragmenting / broadcasting rays',
          'Y_ar': 'طحن وتوزيع متفرع',          'Y_en': 'Grinding and branched dispersion',
          'Z_ar': 'تبعثر وتغلغل دقيق',         'Z_en': 'Scattering and fine permeation'},
    'ت': {'en': 't (Tāʾ)',   'sym': 'Tx',  'const_ar': 'الحسم والختم',             'const_en': 'Decisiveness & Sealing',
          'X_ar': 'تحديد حدّ / قطع',          'X_en': 'Defining a boundary / cutting',
          'Y_ar': 'تثبيت وتكرار منتظم',        'Y_en': 'Fixing and regular repetition',
          'Z_ar': 'إغلاق ونهاية وملكية',       'Z_en': 'Closure, end, and ownership'},
    'ث': {'en': 'th (Thāʾ)', 'sym': "Tx'", 'const_ar': 'التجزئة والانتشار اللطيف', 'const_en': 'Fragmentation & Soft Dispersion',
          'X_ar': 'بعثرة وتفتيت أولي',         'X_en': 'Initial scattering and breaking apart',
          'Y_ar': 'تغلغل وتوزيع في المسام',    'Y_en': 'Fine permeation and porous distribution',
          'Z_ar': 'استقرار منتشر',             'Z_en': 'Diffused stability'},
    'خ': {'en': 'kh (Khāʾ)', 'sym': "B'",  'const_ar': 'الاختراق والاحتكاك الخشن', 'const_en': 'Breaching & Rough Friction',
          'X_ar': 'إحداث فجوة في الحاجز',       'X_en': 'Piercing a gap in the barrier',
          'Y_ar': 'كشط وتفريغ داخلي',          'Y_en': 'Scraping and internal hollowing',
          'Z_ar': 'خلوّ ونفاذ للخارج',         'Z_en': 'Emptiness and outward penetration'},
    'ذ': {'en': 'dh (Dhāl)', 'sym': "Dt'", 'const_ar': 'النفاذ الدقيق والانسياب',  'const_en': 'Subtle Penetration & Flow',
          'X_ar': 'انبعاث دقيق أو إشارة',       'X_en': 'Fine emission or subtle signal',
          'Y_ar': 'ذوبان وسريان في الوسط',     'Y_en': 'Dissolution and smooth streaming',
          'Z_ar': 'تلاشٍ وانقياد تام',         'Z_en': 'Dissipation and total submission'},
    'ض': {'en': 'ḍ (Ḍād)',   'sym': "Sp'", 'const_ar': 'الضغط والامتلاء الجانبي',  'const_en': 'Lateral Pressure & Fullness',
          'X_ar': 'اندفاع بقوة وضغط',           'X_en': 'Forceful, heavy forward thrust',
          'Y_ar': 'عصر وتمدد ثقيل',            'Y_en': 'Compressing and dense expansion',
          'Z_ar': 'إحكام وترسّخ قوي',          'Z_en': 'Firm impact and deep consolidation'},
    'ظ': {'en': 'ẓ (Ẓāʾ)',   'sym': "Tp'", 'const_ar': 'الإحاطة البارزة والعلوّ',  'const_en': 'Elevated Surrounding & Prominence',
          'X_ar': 'بروز يغطي المساحة',          'X_en': 'Prominent rise covering a surface',
          'Y_ar': 'تظليل وحجب كثيف',           'Y_en': 'Dense shadowing and veiling',
          'Z_ar': 'ظهور جليّ أو ستر',          'Z_en': 'Clear emergence or total cover'},
    'غ': {'en': 'gh (Ghayn)','sym': "Po'", 'const_ar': 'الاحتجاب والفيض العميق',   'const_en': 'Veiling & Deep Submersion',
          'X_ar': 'تغطية للمصدر أو انبثاق خفي', 'X_en': 'Covering a source or hidden emergence',
          'Y_ar': 'تغييم وغمر غير مرئي',       'Y_en': 'Clouding and invisible immersion',
          'Z_ar': 'اختفاء وعمق تام',           'Z_en': 'Concealment and total depth'}
}

TRANSLIT_MAP = {
    'kh': 'خ', 'th': 'ث', 'dh': 'ذ', 'sh': 'ش', 'gh': 'غ',
    'a': 'ا', 'b': 'ب', 'j': 'ج', 'd': 'د', 'h': 'ه', 'w': 'و',
    'z': 'ز', 'ḥ': 'ح', 'ṭ': 'ط', 'y': 'ي', 'k': 'ك', 'l': 'ل',
    'm': 'م', 'n': 'ن', 's': 'س', 'ʿ': 'ع', 'f': 'ف', 'ṣ': 'ص',
    'q': 'ق', 'r': 'ر', 't': 'ت', 'ḍ': 'ض', 'ẓ': 'ظ'
}

def parse_input_to_arabic(user_str):
    s = user_str.strip().lower().replace('-', '').replace(' ', '')
    if all(ch in MATRIX_28 for ch in s):
        return list(s)
    result = []
    i = 0
    while i < len(s):
        if i + 1 < len(s) and s[i:i+2] in TRANSLIT_MAP:
            result.append(TRANSLIT_MAP[s[i:i+2]])
            i += 2
        elif s[i] in TRANSLIT_MAP:
            result.append(TRANSLIT_MAP[s[i]])
            i += 1
        else:
            i += 1
    return result

def calculate_alpha(c1, c2, c3):
    letters = [c1, c2, c3]
    if c1 == 'خ':
        return ("B' (Barrier Rupture / انكسار الحاجز)",
                "State of outward penetration and hollowing due to breaching the initial barrier.",
                "حالة نفاذ وتخلخل نتيجة اختراق الحاجز الأولي.")
    if c1 == 'ح':
        if c2 == c3 or 'ر' not in letters:
            return ("α = 0 (Thermal Friction / احتكاك حراري)",
                    "Barrier adheres directly to matter without an extension separator, producing heat or friction.",
                    "التصاق الحاجز بالمادة دون فاصل امتداد، مما يولد طاقة حرارية أو احتكاكاً.")
        return ("α = -1 (Confinement & Solidification / انغلاق وتصلب)",
                "Dominant barrier in Position 1 prevents extension, producing compression and hardening.",
                "سيطرة الحاجز في الموقع الأول ومنع الامتداد، مما يولد الانضغاط والتصلب.")
    if 'ر' in letters and 'ح' in letters and letters.index('ر') < letters.index('ح'):
        return ("α = +1 (Openness & Flow / انفتاح وتدفق)",
                "Extension precedes the barrier, generating fluidity, softness, and free flow.",
                "سبق الامتداد للحاجز يولد الليونة والسريان والتدفق الحر.")
    return ("α = +1 (Free Flow / تدفق حر)",
            "Natural unrestricted flow due to the absence of a blocking barrier in the leading position.",
            "حالة تدفق طبيعي حر لغياب الحاجز المانع في الصدارة.")

def analyze_root_bilingual(root_input, lang_mode="BOTH"):
    chars = parse_input_to_arabic(root_input)
    if len(chars) != 3:
        return "[Error / خطأ]: Please enter a valid 3-letter root (e.g., 'خلق' or 'kh-l-q'). / يرجى إدخال جذر ثلاثي صحيح."

    c1, c2, c3 = chars
    d1, d2, d3 = MATRIX_28[c1], MATRIX_28[c2], MATRIX_28[c3]
    alpha_tag, alpha_en, alpha_ar = calculate_alpha(c1, c2, c3)
    alpha_short = alpha_tag.split(' ') if 'B' in alpha_tag else alpha_tag.split(' (')

    translit_root = f"{d1['en'].split(' ')}-{d2['en'].split(' ')}-{d3['en'].split(' ')}"
    arabic_root = f"{c1}-{c2}-{c3}"
    equation = f"W({translit_root} / {arabic_root}) = f( {d1['sym']} ⊕ {d2['sym']} ⊕ [{alpha_short} · {d3['sym']}] )"

    en_block = f"""
[ENGLISH ANALYSIS]
1. Governing Geometric Equation:
   {equation}
2. Physical State ({alpha_tag}):
   {alpha_en}
3. Functional Breakdown (X ⊕ Y ⊕ Z):
   • Position 1 [X - Agent]     ({d1['en']} -> {d1['sym']}): {d1['X_en']} [{d1['const_en']}].
   • Position 2 [Y - Mechanism] ({d2['en']} -> {d2['sym']}): {d2['Y_en']} [{d2['const_en']}].
   • Position 3 [Z - Outcome]   ({d3['en']} -> {d3['sym']}): {d3['Z_en']} [{d3['const_en']}].
4. Synthesized Holistic Meaning:
   The event initiates with [{d1['X_en'].lower()}], is processed via [{d2['Y_en'].lower()}], and stabilizes into [{d3['Z_en'].lower()}].
"""

    ar_block = f"""
[التحليل باللغة العربية]
1. المعادلة الهندسية الحاكمة:
   {equation}
2. الحالة الفيزيائية ({alpha_tag}):
   {alpha_ar}
3. التفكيك الوظيفي للمواقع الثلاثة (X ⊕ Y ⊕ Z):
   • الموقع الأول [X - الفاعل]  ({c1} -> {d1['sym']}): {d1['X_ar']} [{d1['const_ar']}].
   • الموقع الثاني [Y - الآلية] ({c2} -> {d2['sym']}): {d2['Y_ar']} [{d2['const_ar']}].
   • الموقع الثالث [Z - النتيجة] ({c3} -> {d3['sym']}): {d3['Z_ar']} [{d3['const_ar']}].
4. التركيب الدلالي الكلي:
   يبدأ الحدث بـ [{d1['X_ar']}]، وتتم معالجته عبر [{d2['Y_ar']}]، لينتهي إلى حالة [{d3['Z_ar']}].
"""

    header = f"\n{'='*72}\nROOT ANALYSIS / تحليل الجذر: [{translit_root.upper()}] | ({arabic_root})\n{'='*72}"
    footer = f"{'='*72}\n"

    if lang_mode == "EN":
        return header + en_block + footer
    elif lang_mode == "AR":
        return header + ar_block + footer
    return header + en_block + "-"*72 + ar_block + footer

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Dual Semantic Generation Model Engine (v5 - 28 Symbols)")
    parser.add_argument("-r", "--root", type=str, help="3-letter Arabic or transliterated root (e.g., خلق or kh-l-q)")
    parser.add_argument("-l", "--lang", type=str, choices=["EN", "AR", "BOTH"], default="BOTH", help="Output language mode")
    args = parser.parse_args()

    if args.root:
        print(analyze_root_bilingual(args.root, lang_mode=args.lang))
        sys.exit(0)

    print("=== Dual Semantic Generation Engine (v5) | محرك التوليد الدلالي المزدوج ===")
    print("Supported Inputs / صيغ الإدخال المدعومة: Arabic ('خلق') OR Latin ('kh-l-q', 'ksr', 'ghfr')")
    for sample in ["kh-l-q", "gh-f-r", "k-s-r"]:
        print(analyze_root_bilingual(sample, lang_mode="BOTH"))

    lang = input("Select Output Language [EN / AR / BOTH] (Default: BOTH): ").strip().upper()
    if lang not in ["EN", "AR", "BOTH"]:
        lang = "BOTH"

    while True:
        user_root = input("\nEnter 3-letter root (or 'exit' / 'خروج'): ")
        if user_root.strip().lower() in ['exit', 'quit', 'خروج']:
            break
        print(analyze_root_bilingual(user_root, lang_mode=lang))
