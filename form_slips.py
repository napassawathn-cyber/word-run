#!/usr/bin/env python3
"""Prepared wrong-POS family-form explanations for the meaning-to-word challenge.

Each entry is a typed family member whose part of speech differs from the
headword as used in the card definition. Inflections of the same word and POS
(e.g. calculated / calculates for calculate) are not listed here; the existing
ending rule still counts those as correct.
"""

# Head is a verb (definition starts with "to "): typed form is another POS.
_V = "แต่โจทย์ขึ้นต้นด้วย to แปลว่าถามหากริยา คำตอบคือ"
# Other heads: noun / adjective / adverb.
_N = "แต่โจทย์ถามหาคำนาม คำตอบคือ"
_A = "แต่โจทย์ถามหาคำคุณศัพท์ คำตอบคือ"
_D = "แต่โจทย์ถามหาคำวิเศษณ์ คำตอบคือ"


def _e(form, pos, meaning, clause, head):
    return f"{form} เป็น{pos} ({meaning}) {clause} {head}"


FORM_SLIPS: dict[str, dict[str, str]] = {
    # ----- formal verbs -----
    "formal-postpone": {
        "postponement": _e("postponement", "คำนาม", "การเลื่อนออกไป", _V, "postpone"),
    },
    "formal-investigate": {
        "investigation": _e("investigation", "คำนาม", "การตรวจสอบ / การสืบหาข้อเท็จจริง", _V, "investigate"),
        "investigative": _e("investigative", "คำคุณศัพท์", "ที่เกี่ยวกับการสืบสวน", _V, "investigate"),
    },
    "formal-continue": {
        "continuation": _e("continuation", "คำนาม", "การทำต่อไป / ความต่อเนื่อง", _V, "continue"),
    },
    "formal-establish": {
        "establishment": _e("establishment", "คำนาม", "การจัดตั้ง / สถาบันที่จัดตั้งขึ้น", _V, "establish"),
    },
    "formal-require": {
        "requirement": _e("requirement", "คำนาม", "ข้อกำหนด / สิ่งที่จำเป็นต้องมี", _V, "require"),
    },
    "formal-provide": {
        "provision": _e("provision", "คำนาม", "การจัดให้ / สิ่งที่จัดไว้ให้", _V, "provide"),
    },
    "formal-demonstrate": {
        "demonstration": _e("demonstration", "คำนาม", "การแสดงให้เห็น", _V, "demonstrate"),
        "demonstrable": _e("demonstrable", "คำคุณศัพท์", "ที่แสดงให้เห็นได้", _V, "demonstrate"),
    },
    "formal-examine": {
        "examination": _e("examination", "คำนาม", "การตรวจดูอย่างละเอียด", _V, "examine"),
    },
    "formal-consider": {
        "consideration": _e("consideration", "คำนาม", "การพิจารณา", _V, "consider"),
        "considerable": _e("considerable", "คำคุณศัพท์", "มากพอสมควร", _V, "consider"),
    },
    "formal-discuss": {
        "discussion": _e("discussion", "คำนาม", "การอภิปราย", _V, "discuss"),
    },
    "formal-determine": {
        "determination": _e("determination", "คำนาม", "การหาค่า / การสรุปให้แน่นอน", _V, "determine"),
    },
    "formal-indicate": {
        "indication": _e("indication", "คำนาม", "ข้อบ่งชี้", _V, "indicate"),
        "indicator": _e("indicator", "คำนาม", "ตัวบ่งชี้", _V, "indicate"),
    },
    "formal-propose": {
        "proposal": _e("proposal", "คำนาม", "ข้อเสนอ", _V, "propose"),
    },
    "formal-eliminate": {
        "elimination": _e("elimination", "คำนาม", "การกำจัดออกให้หมด", _V, "eliminate"),
    },
    "formal-maintain": {
        "maintenance": _e("maintenance", "คำนาม", "การรักษาให้คงที่", _V, "maintain"),
    },
    "formal-constitute": {
        "constituent": _e("constituent", "คำนามหรือคำคุณศัพท์", "ส่วนประกอบ", _V, "constitute"),
        "constitution": _e("constitution", "คำนาม", "องค์ประกอบ / การก่อตั้ง", _V, "constitute"),
    },
    "formal-calculate": {
        "calculation": _e("calculation", "คำนาม", "การคำนวณ", _V, "calculate"),
    },
    "formal-utilise": {
        "utilisation": _e("utilisation", "คำนาม", "การใช้ประโยชน์", _V, "utilise"),
    },
    "formal-commence": {
        "commencement": _e("commencement", "คำนาม", "การเริ่มต้น", _V, "commence"),
    },
    "formal-conclude": {
        "conclusion": _e("conclusion", "คำนาม", "ข้อสรุป / การยุติ", _V, "conclude"),
        "conclusive": _e("conclusive", "คำคุณศัพท์", "ที่สรุปได้ชัด", _V, "conclude"),
    },
    "formal-assess": {
        "assessment": _e("assessment", "คำนาม", "การประเมิน", _V, "assess"),
    },
    "formal-analyse": {
        "analysis": _e("analysis", "คำนาม", "การวิเคราะห์", _V, "analyse"),
        "analytical": _e("analytical", "คำคุณศัพท์", "ที่เกี่ยวกับการวิเคราะห์", _V, "analyse"),
    },
    "formal-attenuate": {
        "attenuation": _e("attenuation", "คำนาม", "การทำให้อ่อนลง", _V, "attenuate"),
    },
    "formal-inhibit": {
        "inhibition": _e("inhibition", "คำนาม", "การยับยั้ง", _V, "inhibit"),
        "inhibitor": _e("inhibitor", "คำนาม", "สารยับยั้ง", _V, "inhibit"),
    },
    "formal-facilitate": {
        "facilitation": _e("facilitation", "คำนาม", "การอำนวยให้ง่ายขึ้น", _V, "facilitate"),
        "facilitator": _e("facilitator", "คำนาม", "ผู้หรือสิ่งที่อำนวยให้ง่ายขึ้น", _V, "facilitate"),
    },
    "formal-enhance": {
        "enhancement": _e("enhancement", "คำนาม", "การเสริมให้ดีหรือแรงขึ้น", _V, "enhance"),
    },
    "formal-omit": {
        "omission": _e("omission", "คำนาม", "การละไว้ / สิ่งที่ไม่ได้ใส่", _V, "omit"),
    },
    "formal-precede": {
        "precedent": _e("precedent", "คำนาม", "บรรทัดฐาน / สิ่งที่เกิดขึ้นมาก่อน", _V, "precede"),
    },
    "formal-exceed": {
        "excess": _e("excess", "คำนาม", "ปริมาณที่เกิน", _V, "exceed"),
        "excessive": _e("excessive", "คำคุณศัพท์", "ที่มากเกินไป", _V, "exceed"),
    },
    "formal-restrict": {
        "restriction": _e("restriction", "คำนาม", "ข้อจำกัด", _V, "restrict"),
    },
    "formal-acquire": {
        "acquisition": _e("acquisition", "คำนาม", "การได้มา", _V, "acquire"),
    },
    "formal-derive": {
        "derivation": _e("derivation", "คำนาม", "การได้มาจาก / ที่มา", _V, "derive"),
        "derivative": _e("derivative", "คำคุณศัพท์หรือคำนาม", "ที่อนุพัทธ์มา / สารอนุพันธ์", _V, "derive"),
    },
    "formal-illustrate": {
        "illustration": _e("illustration", "คำนาม", "ตัวอย่างประกอบ / ภาพประกอบ", _V, "illustrate"),
        "illustrative": _e("illustrative", "คำคุณศัพท์", "ที่ใช้ยกตัวอย่างให้เห็นภาพ", _V, "illustrate"),
    },
    "formal-emphasise": {
        "emphasis": _e("emphasis", "คำนาม", "การเน้น / จุดเน้น", _V, "emphasise"),
        "emphatic": _e("emphatic", "คำคุณศัพท์", "ที่เน้นอย่างชัด", _V, "emphasise"),
    },
    "formal-clarify": {
        "clarification": _e("clarification", "คำนาม", "การทำให้ชัดเจน", _V, "clarify"),
        "clear": _e("clear", "คำคุณศัพท์", "ที่ชัดเจน", _V, "clarify"),
    },
    "formal-interpret": {
        "interpretation": _e("interpretation", "คำนาม", "การตีความ", _V, "interpret"),
    },
    "formal-predict": {
        "prediction": _e("prediction", "คำนาม", "คำทำนาย", _V, "predict"),
        "predictable": _e("predictable", "คำคุณศัพท์", "ที่ทำนายได้", _V, "predict"),
    },
    "formal-confirm": {
        "confirmation": _e("confirmation", "คำนาม", "การยืนยัน", _V, "confirm"),
    },
    "formal-distinguish": {
        "distinction": _e("distinction", "คำนาม", "ข้อแตกต่าง", _V, "distinguish"),
        "distinct": _e("distinct", "คำคุณศัพท์", "ที่แตกต่างอย่างชัด", _V, "distinguish"),
    },
    "formal-identify": {
        "identification": _e("identification", "คำนาม", "การระบุ / การจำแนก", _V, "identify"),
        "identifiable": _e("identifiable", "คำคุณศัพท์", "ที่ระบุได้", _V, "identify"),
    },
    "formal-summarise": {
        "summary": _e("summary", "คำนาม", "บทสรุป", _V, "summarise"),
    },
    "formal-substitute": {
        "substitution": _e("substitution", "คำนาม", "การใช้แทน", _V, "substitute"),
    },
    "formal-compensate": {
        "compensation": _e("compensation", "คำนาม", "การชดเชย", _V, "compensate"),
        "compensatory": _e("compensatory", "คำคุณศัพท์", "ที่ใช้ชดเชย", _V, "compensate"),
    },
    "formal-contribute": {
        "contribution": _e("contribution", "คำนาม", "ส่วนที่ทำให้เกิด", _V, "contribute"),
        "contributor": _e("contributor", "คำนาม", "ผู้หรือสิ่งที่มีส่วนทำให้เกิด", _V, "contribute"),
    },
    "formal-fluctuate": {
        "fluctuation": _e("fluctuation", "คำนาม", "ความผันผวน", _V, "fluctuate"),
    },
    "formal-allocate": {
        "allocation": _e("allocation", "คำนาม", "การจัดสรร", _V, "allocate"),
    },
    "formal-compile": {
        "compilation": _e("compilation", "คำนาม", "สิ่งที่รวบรวมจัดทำ", _V, "compile"),
    },
    "formal-extract": {
        "extraction": _e("extraction", "คำนาม", "การสกัด / การดึงออกมา", _V, "extract"),
        "extractable": _e("extractable", "คำคุณศัพท์", "ที่สกัดได้", _V, "extract"),
    },
    "formal-infer": {
        "inference": _e("inference", "คำนาม", "ข้ออนุมาน", _V, "infer"),
    },
    "formal-justify": {
        "justification": _e("justification", "คำนาม", "เหตุผลสนับสนุน", _V, "justify"),
    },
    "formal-modify": {
        "modification": _e("modification", "คำนาม", "การดัดแปลงเล็กน้อย", _V, "modify"),
    },
    "formal-minimise": {
        "minimum": _e("minimum", "คำนาม", "ค่าต่ำสุด", _V, "minimise"),
        "minimal": _e("minimal", "คำคุณศัพท์", "ที่น้อยที่สุด", _V, "minimise"),
    },
    "formal-verify": {
        "verification": _e("verification", "คำนาม", "การตรวจสอบความถูกต้อง", _V, "verify"),
    },
    "formal-transform": {
        "transformation": _e("transformation", "คำนาม", "การเปลี่ยนรูปอย่างสิ้นเชิง", _V, "transform"),
    },
    "formal-submit": {
        "submission": _e("submission", "คำนาม", "การส่งอย่างเป็นทางการ", _V, "submit"),
    },
    "formal-restore": {
        "restoration": _e("restoration", "คำนาม", "การทำให้กลับสู่สภาพเดิม", _V, "restore"),
    },
    "formal-prohibit": {
        "prohibition": _e("prohibition", "คำนาม", "ข้อห้าม", _V, "prohibit"),
    },
    "formal-intervene": {
        "intervention": _e("intervention", "คำนาม", "การเข้าแทรก / การแทรกแซง", _V, "intervene"),
    },
    "formal-reveal": {
        "revelation": _e("revelation", "คำนาม", "สิ่งที่ถูกเปิดเผย", _V, "reveal"),
    },
    "formal-exclude": {
        "exclusion": _e("exclusion", "คำนาม", "การตัดออก", _V, "exclude"),
        "exclusive": _e("exclusive", "คำคุณศัพท์", "ที่ตัดผู้อื่นออก / เฉพาะ", _V, "exclude"),
    },
    # ----- formal adverbs -----
    "formal-approximately": {
        "approximate": _e("approximate", "คำคุณศัพท์หรือกริยา", "โดยประมาณ / ประมาณค่า", _D, "approximately"),
        "approximation": _e("approximation", "คำนาม", "ค่าประมาณ", _D, "approximately"),
    },
    "formal-consequently": {
        "consequence": _e("consequence", "คำนาม", "ผลที่ตามมา", _D, "consequently"),
        "consequent": _e("consequent", "คำคุณศัพท์", "ที่เป็นผลตามมา", _D, "consequently"),
    },
    # ----- formal adjectives -----
    "formal-sufficient": {
        "sufficiently": _e("sufficiently", "คำวิเศษณ์", "อย่างเพียงพอ", _A, "sufficient"),
        "sufficiency": _e("sufficiency", "คำนาม", "ความเพียงพอ", _A, "sufficient"),
    },
    "formal-significant": {
        "significance": _e("significance", "คำนาม", "นัยสำคัญ", _A, "significant"),
        "significantly": _e("significantly", "คำวิเศษณ์", "อย่างมีนัยสำคัญ", _A, "significant"),
    },
    "formal-subsequent": {
        "subsequently": _e("subsequently", "คำวิเศษณ์", "หลังจากนั้น", _A, "subsequent"),
    },
    "formal-prior": {
        "priority": _e("priority", "คำนาม", "ความสำคัญอันดับก่อน", _A, "prior"),
        "prioritise": _e("prioritise", "กริยา", "จัดลำดับความสำคัญ", _A, "prior"),
    },
    "formal-initial": {
        "initially": _e("initially", "คำวิเศษณ์", "ในตอนแรก", _A, "initial"),
        "initiate": _e("initiate", "กริยา", "เริ่มต้น", _A, "initial"),
    },
    "formal-substantial": {
        "substantially": _e("substantially", "คำวิเศษณ์", "อย่างมากพอสมควร", _A, "substantial"),
    },
    "formal-essential": {
        "essentially": _e("essentially", "คำวิเศษณ์", "โดยพื้นฐาน", _A, "essential"),
        "essence": _e("essence", "คำนาม", "สาระสำคัญ", _A, "essential"),
    },
    "formal-inherent": {
        "inherently": _e("inherently", "คำวิเศษณ์", "โดยธรรมชาติ", _A, "inherent"),
    },
    "formal-consistent": {
        "consistency": _e("consistency", "คำนาม", "ความสอดคล้อง / ความคงเส้นคงวา", _A, "consistent"),
        "consistently": _e("consistently", "คำวิเศษณ์", "อย่างคงเส้นคงวา", _A, "consistent"),
    },
    "formal-relevant": {
        "relevance": _e("relevance", "คำนาม", "ความเกี่ยวข้องโดยตรง", _A, "relevant"),
    },
    "formal-valid": {
        "validity": _e("validity", "คำนาม", "ความถูกต้องน่าเชื่อถือ", _A, "valid"),
        "validate": _e("validate", "กริยา", "ทำให้ใช้ได้ / ตรวจสอบว่าใช้ได้", _A, "valid"),
    },
    "formal-reliable": {
        "reliability": _e("reliability", "คำนาม", "ความเชื่อถือได้", _A, "reliable"),
        "reliably": _e("reliably", "คำวิเศษณ์", "อย่างเชื่อถือได้", _A, "reliable"),
    },
    "formal-negligible": {
        "negligibly": _e("negligibly", "คำวิเศษณ์", "น้อยจนไม่นับ", _A, "negligible"),
    },
    "formal-tentative": {
        "tentatively": _e("tentatively", "คำวิเศษณ์", "อย่างยังไม่สรุปแน่นอน", _A, "tentative"),
        "tentativeness": _e("tentativeness", "คำนาม", "ความยังไม่สรุปแน่นอน", _A, "tentative"),
    },
    "formal-explicit": {
        "explicitly": _e("explicitly", "คำวิเศษณ์", "อย่างชัดเจนโดยตรง", _A, "explicit"),
        "explicitness": _e("explicitness", "คำนาม", "ความที่กล่าวไว้ชัดเจน", _A, "explicit"),
    },
    "formal-implicit": {
        "implicitly": _e("implicitly", "คำวิเศษณ์", "เป็นนัย", _A, "implicit"),
        "implication": _e("implication", "คำนาม", "นัย / ข้อสืบเนื่อง", _A, "implicit"),
    },
    "formal-residual": {
        "residue": _e("residue", "คำนาม", "สิ่งตกค้าง", _A, "residual"),
        "residually": _e("residually", "คำวิเศษณ์", "อย่างตกค้าง", _A, "residual"),
    },
    "formal-predominant": {
        "predominantly": _e("predominantly", "คำวิเศษณ์", "เป็นส่วนใหญ่", _A, "predominant"),
        "predominance": _e("predominance", "คำนาม", "ความเป็นส่วนใหญ่", _A, "predominant"),
    },
    "formal-conventional": {
        "conventionally": _e("conventionally", "คำวิเศษณ์", "ตามวิธีที่ใช้กันทั่วไป", _A, "conventional"),
        "convention": _e("convention", "คำนาม", "ธรรมเนียม / วิธีที่ใช้กันทั่วไป", _A, "conventional"),
    },
    "formal-novel": {
        "novelty": _e("novelty", "คำนาม", "ความแปลกใหม่", _A, "novel"),
        "novelly": _e("novelly", "คำวิเศษณ์", "อย่างแปลกใหม่", _A, "novel"),
    },
    # ----- formal nouns -----
    "formal-discrepancy": {
        "discrepant": _e("discrepant", "คำคุณศัพท์", "ที่ไม่ตรงกัน", _N, "discrepancy"),
    },
    "formal-hypothesis": {
        "hypothesise": _e("hypothesise", "กริยา", "ตั้งสมมติฐาน", _N, "hypothesis"),
    },
    "formal-implication": {
        "imply": _e("imply", "กริยา", "สื่อเป็นนัย", _N, "implication"),
        "implied": _e("implied", "กริยาหรือคำคุณศัพท์", "ที่สื่อเป็นนัย / ที่เป็นนัย", _N, "implication"),
    },
    "formal-limitation": {
        "limit": _e("limit", "กริยาหรือคำนาม", "จำกัด / ขีดจำกัด", _N, "limitation"),
        "limited": _e("limited", "คำคุณศัพท์หรือกริยา", "ที่ถูกจำกัด", _N, "limitation"),
    },
    "formal-methodology": {
        "methodological": _e("methodological", "คำคุณศัพท์", "ที่เกี่ยวกับระเบียบวิธี", _N, "methodology"),
    },
    "formal-phenomenon": {
        "phenomenal": _e("phenomenal", "คำคุณศัพท์", "ที่น่าทึ่ง / ที่เป็นปรากฏการณ์", _N, "phenomenon"),
    },
    "formal-variable": {
        "vary": _e("vary", "กริยา", "แปรผัน", _N, "variable"),
    },
    # ----- bio -----
    "bio-inoculum": {
        "inoculate": _e("inoculate", "กริยา", "หยอดหัวเชื้อ / ปลูกเชื้อ", _N, "inoculum"),
    },
    "bio-virulence": {
        "virulent": _e("virulent", "คำคุณศัพท์", "ที่ก่อโรคได้รุนแรง", _N, "virulence"),
        "avirulent": _e("avirulent", "คำคุณศัพท์", "ที่ไม่ก่อโรค", _N, "virulence"),
    },
    "bio-susceptibility": {
        "susceptible": _e("susceptible", "คำคุณศัพท์", "ที่ไวต่อยาหรือต่อการติดเชื้อ", _N, "susceptibility"),
    },
    "bio-fastidious": {
        "fastidiously": _e("fastidiously", "คำวิเศษณ์", "อย่างเลี้ยงยาก", _A, "fastidious"),
    },
    "bio-haemolysis": {
        "haemolytic": _e("haemolytic", "คำคุณศัพท์", "ที่ทำให้เม็ดเลือดแดงแตก", _N, "haemolysis"),
    },
    "bio-colonisation": {
        "colonise": _e("colonise", "กริยา", "เข้าอาศัยและเจริญ", _N, "colonisation"),
    },
    "bio-opportunistic": {
        "opportunist": _e("opportunist", "คำนาม", "เชื้อหรือสิ่งที่ฉวยโอกาส", _A, "opportunistic"),
    },
    "bio-aseptic": {
        "asepsis": _e("asepsis", "คำนาม", "ภาวะปลอดเชื้อ", _A, "aseptic"),
    },
    "bio-enrichment": {
        "enrich": _e("enrich", "กริยา", "เพิ่มจำนวนเชื้อเป้าหมาย", _N, "enrichment"),
        "enriched": _e("enriched", "กริยาหรือคำคุณศัพท์", "ที่ถูกเพิ่มจำนวนแล้ว", _N, "enrichment"),
    },
    "bio-selective-medium": {
        "selective": _e("selective", "คำคุณศัพท์", "แบบเลือก / ที่ยอมให้บางอย่างเจริญ", _N, "selective medium"),
    },
    "bio-viable": {
        "viability": _e("viability", "คำนาม", "ความมีชีวิตและเจริญได้", _A, "viable"),
    },
    "bio-anaerobe": {
        "anaerobic": _e("anaerobic", "คำคุณศัพท์", "ที่เจริญโดยไม่มีออกซิเจน", _N, "anaerobe"),
    },
    "bio-specificity": {
        "specific": _e("specific", "คำคุณศัพท์", "ที่จำเพาะ", _N, "specificity"),
        "specifically": _e("specifically", "คำวิเศษณ์", "อย่างจำเพาะ", _N, "specificity"),
    },
    "bio-sensitivity": {
        "sensitive": _e("sensitive", "คำคุณศัพท์", "ที่ไว", _N, "sensitivity"),
    },
    "bio-coagulase": {
        "coagulase-positive": _e("coagulase-positive", "คำคุณศัพท์", "ที่ให้ผลบวกต่อโคอะกูเลส", _N, "coagulase"),
    },
    "bio-opsonisation": {
        "opsonise": _e("opsonise", "กริยา", "เคลือบเชื้อให้ถูกกินได้ง่ายขึ้น", _N, "opsonisation"),
    },
    "bio-complement": {
        "complementary": _e("complementary", "คำคุณศัพท์", "ที่เสริมกัน / ที่เกี่ยวกับระบบคอมพลีเมนต์", _N, "complement"),
    },
    "bio-phagocytosis": {
        "phagocytic": _e("phagocytic", "คำคุณศัพท์", "ที่เกี่ยวกับการกลืนกิน", _N, "phagocytosis"),
    },
    "bio-hypersensitivity": {
        "hypersensitive": _e("hypersensitive", "คำคุณศัพท์", "ที่ตอบสนองไวเกิน", _N, "hypersensitivity"),
    },
    "bio-tolerance": {
        "tolerant": _e("tolerant", "คำคุณศัพท์", "ที่ทนต่อแอนติเจน", _N, "tolerance"),
        "tolerise": _e("tolerise", "กริยา", "ทำให้ทนต่อแอนติเจน", _N, "tolerance"),
    },
    "bio-autoimmunity": {
        "autoimmune": _e("autoimmune", "คำคุณศัพท์", "ที่ต่อต้านตนเอง", _N, "autoimmunity"),
    },
    "bio-neutralisation": {
        "neutralise": _e("neutralise", "กริยา", "ทำให้เป็นกลาง / ยับยั้งฤทธิ์", _N, "neutralisation"),
        "neutralising": _e("neutralising", "กริยาหรือคำคุณศัพท์", "ที่ยับยั้งฤทธิ์", _N, "neutralisation"),
    },
    "bio-antigen-presentation": {
        "antigen-presenting": _e("antigen-presenting", "คำคุณศัพท์", "ที่นำเสนอแอนติเจน", _N, "antigen presentation"),
    },
    "bio-apoptosis": {
        "apoptotic": _e("apoptotic", "คำคุณศัพท์", "ที่เกี่ยวกับการตายแบบโปรแกรม", _N, "apoptosis"),
    },
    "bio-adaptive": {
        "adapt": _e("adapt", "กริยา", "ปรับตัว", _A, "adaptive"),
        "adaptation": _e("adaptation", "คำนาม", "การปรับตัว", _A, "adaptive"),
    },
    "bio-anergy": {
        "anergic": _e("anergic", "คำคุณศัพท์", "ที่ไม่ตอบสนองต่อแอนติเจน", _N, "anergy"),
    },
    "bio-monoclonal": {
        "clone": _e("clone", "คำนาม", "โคลน / กลุ่มเซลล์จากต้นกำเนิดเดียว", _A, "monoclonal"),
    },
    "bio-chemotaxis": {
        "chemotactic": _e("chemotactic", "คำคุณศัพท์", "ที่เกี่ยวกับการเคลื่อนที่เข้าหรือหนีสารเคมี", _N, "chemotaxis"),
    },
    "bio-attenuation": {
        "attenuate": _e("attenuate", "กริยา", "ทำเชื้อให้โรคอ่อนลง", _N, "attenuation"),
        "attenuated": _e("attenuated", "กริยาหรือคำคุณศัพท์", "ที่ถูกทำให้อ่อนลง", _N, "attenuation"),
    },
    "bio-transpiration": {
        "transpire": _e("transpire", "กริยา", "คายน้ำ", _N, "transpiration"),
        "transpirational": _e("transpirational", "คำคุณศัพท์", "ที่เกี่ยวกับการคายน้ำ", _N, "transpiration"),
    },
    "bio-meristem": {
        "meristematic": _e("meristematic", "คำคุณศัพท์", "ที่เป็นเนื้อเยื่อเจริญ", _N, "meristem"),
    },
    "bio-osmoregulation": {
        "osmoregulatory": _e("osmoregulatory", "คำคุณศัพท์", "ที่ควบคุมสมดุลน้ำและสารละลาย", _N, "osmoregulation"),
    },
    "bio-stomata": {
        "stomatal": _e("stomatal", "คำคุณศัพท์", "ที่เกี่ยวกับปากใบ", _N, "stomata"),
    },
    "bio-homeostasis": {
        "homeostatic": _e("homeostatic", "คำคุณศัพท์", "ที่คงตัวภายในร่างกาย", _N, "homeostasis"),
    },
    "bio-photoperiod": {
        "photoperiodic": _e("photoperiodic", "คำคุณศัพท์", "ที่ตอบสนองต่อช่วงแสง", _N, "photoperiod"),
    },
    "bio-turgor": {
        "turgid": _e("turgid", "คำคุณศัพท์", "ที่เต่ง", _N, "turgor"),
    },
    "bio-lignification": {
        "lignified": _e("lignified", "กริยาหรือคำคุณศัพท์", "ที่สะสมลิกนินแล้ว", _N, "lignification"),
    },
    "bio-diploid": {
        "diploidy": _e("diploidy", "คำนาม", "ภาวะที่มีโครโมโซมสองชุด", _A, "diploid"),
    },
    "bio-morphology": {
        "morphological": _e("morphological", "คำคุณศัพท์", "ที่เกี่ยวกับรูปร่างลักษณะ", _N, "morphology"),
        "morphologically": _e("morphologically", "คำวิเศษณ์", "ในทางรูปร่างลักษณะ", _N, "morphology"),
    },
    "bio-mutualism": {
        "mutualistic": _e("mutualistic", "คำคุณศัพท์", "ที่ได้ประโยชน์ร่วมกัน", _N, "mutualism"),
    },
    "bio-translocation": {
        "translocate": _e("translocate", "กริยา", "ลำเลียงสารอาหาร", _N, "translocation"),
        "translocated": _e("translocated", "กริยาหรือคำคุณศัพท์", "ที่ถูกลำเลียงแล้ว", _N, "translocation"),
    },
    "bio-cuticle": {
        "cuticular": _e("cuticular", "คำคุณศัพท์", "ที่เกี่ยวกับชั้นคิวติเคิล", _N, "cuticle"),
    },
    "bio-abscission": {
        "abscise": _e("abscise", "กริยา", "หลุดร่วง", _N, "abscission"),
    },
    # ----- food -----
    "food-denaturation": {
        "denature": _e("denature", "กริยา", "ทำให้เสียสภาพธรรมชาติ", _N, "denaturation"),
        "denatured": _e("denatured", "กริยาหรือคำคุณศัพท์", "ที่เสียสภาพธรรมชาติแล้ว", _N, "denaturation"),
    },
    "food-bioavailability": {
        "bioavailable": _e("bioavailable", "คำคุณศัพท์", "ที่ร่างกายดูดซึมและใช้ได้", _N, "bioavailability"),
    },
    "food-gelatinisation": {
        "gelatinise": _e("gelatinise", "กริยา", "เกิดเจลาติไนเซชัน", _N, "gelatinisation"),
        "gelatinised": _e("gelatinised", "กริยาหรือคำคุณศัพท์", "ที่เกิดเจลาติไนเซชันแล้ว", _N, "gelatinisation"),
    },
    "food-emulsion": {
        "emulsify": _e("emulsify", "กริยา", "ทำเป็นอิมัลชัน", _N, "emulsion"),
    },
    "food-rancidity": {
        "rancid": _e("rancid", "คำคุณศัพท์", "ที่หืน", _N, "rancidity"),
    },
    "food-antioxidant": {
        "antioxidative": _e("antioxidative", "คำคุณศัพท์", "ที่ต้านออกซิเดชัน", _N, "antioxidant"),
    },
    "food-hydrolysis": {
        "hydrolyse": _e("hydrolyse", "กริยา", "แยกพันธะด้วยน้ำ", _N, "hydrolysis"),
        "hydrolytic": _e("hydrolytic", "คำคุณศัพท์", "ที่เกี่ยวกับไฮโดรลิซิส", _N, "hydrolysis"),
    },
    "food-caramelisation": {
        "caramelise": _e("caramelise", "กริยา", "ทำให้น้ำตาลเป็นคาราเมล", _N, "caramelisation"),
    },
    "food-retrogradation": {
        "retrograde": _e("retrograde", "กริยาหรือคำคุณศัพท์", "จัดเรียงใหม่ / ที่เกิดรีโทรเกรเดชัน", _N, "retrogradation"),
    },
    "food-peroxidation": {
        "peroxidise": _e("peroxidise", "กริยา", "เกิดเปอร์ออกซิเดชัน", _N, "peroxidation"),
    },
    "food-hydrogenation": {
        "hydrogenate": _e("hydrogenate", "กริยา", "เติมไฮโดรเจน", _N, "hydrogenation"),
        "hydrogenated": _e("hydrogenated", "กริยาหรือคำคุณศัพท์", "ที่ถูกเติมไฮโดรเจนแล้ว", _N, "hydrogenation"),
    },
    "food-polyphenol": {
        "polyphenolic": _e("polyphenolic", "คำคุณศัพท์", "ที่เป็นโพลีฟีนอล", _N, "polyphenol"),
    },
    "food-glycaemic": {
        "glycaemia": _e("glycaemia", "คำนาม", "ระดับน้ำตาลในเลือด", _A, "glycaemic"),
    },
    "food-fortification": {
        "fortify": _e("fortify", "กริยา", "เสริมสารอาหาร", _N, "fortification"),
        "fortified": _e("fortified", "กริยาหรือคำคุณศัพท์", "ที่ถูกเสริมสารอาหารแล้ว", _N, "fortification"),
    },
    "food-amphiphilic": {
        "amphiphile": _e("amphiphile", "คำนาม", "โมเลกุลที่มีทั้งส่วนชอบน้ำและไม่ชอบน้ำ", _A, "amphiphilic"),
    },
    "food-volatile": {
        "volatility": _e("volatility", "คำนาม", "ความระเหยง่าย", _A, "volatile"),
        "volatilise": _e("volatilise", "กริยา", "ทำให้ระเหย", _A, "volatile"),
    },
    "food-unsaturated": {
        "unsaturation": _e("unsaturation", "คำนาม", "ภาวะไม่อิ่มตัว / การมีพันธะคู่", _A, "unsaturated"),
        "saturate": _e("saturate", "กริยา", "ทำให้อิ่มตัว", _A, "unsaturated"),
    },
    "food-coagulation": {
        "coagulate": _e("coagulate", "กริยา", "จับตัวเป็นก้อน", _N, "coagulation"),
        "coagulated": _e("coagulated", "กริยาหรือคำคุณศัพท์", "ที่จับตัวเป็นก้อนแล้ว", _N, "coagulation"),
    },
    "food-hydrophobic": {
        "hydrophobicity": _e("hydrophobicity", "คำนาม", "ความไม่ชอบน้ำ", _A, "hydrophobic"),
        "hydrophobe": _e("hydrophobe", "คำนาม", "สารหรือส่วนที่ไม่ชอบน้ำ", _A, "hydrophobic"),
    },
    "food-crystallisation": {
        "crystallise": _e("crystallise", "กริยา", "ตกผลึก", _N, "crystallisation"),
        "crystalline": _e("crystalline", "คำคุณศัพท์", "ที่เป็นผลึก", _N, "crystallisation"),
    },
    "food-hygroscopic": {
        "hygroscopicity": _e("hygroscopicity", "คำนาม", "ความสามารถในการดูดความชื้นจากอากาศ", _A, "hygroscopic"),
    },
    "food-amylose": {
        "amylose-rich": _e("amylose-rich", "คำคุณศัพท์", "ที่มีอะไมโลสสูง", _N, "amylose"),
    },
    "food-digestibility": {
        "digestible": _e("digestible", "คำคุณศัพท์", "ที่ย่อยได้", _N, "digestibility"),
        "digest": _e("digest", "กริยา", "ย่อย", _N, "digestibility"),
    },
    "food-chelation": {
        "chelate": _e("chelate", "กริยาหรือคำนาม", "จับไอออนแบบตะกร้อ / สารคีเลต", _N, "chelation"),
        "chelating": _e("chelating", "กริยาหรือคำคุณศัพท์", "ที่จับไอออนแบบตะกร้อ", _N, "chelation"),
    },
    "food-viscosity": {
        "viscous": _e("viscous", "คำคุณศัพท์", "ที่หนืด", _N, "viscosity"),
        "viscoelastic": _e("viscoelastic", "คำคุณศัพท์", "ที่ทั้งหนืดและยืดหยุ่น", _N, "viscosity"),
    },
}
