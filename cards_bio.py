# Bio cards from starred Sem 2 2026 courses.
# Plausible subject sentences; do not claim they come from lectures.
# Australian spelling (opsonisation, haemolysis, titre, colonisation, leucocyte, neutralisation).

def bio():
    cards = []

    def add(**k):
        k.setdefault("category", "bio")
        k.setdefault("picture", "none")
        cards.append(k)

    # --- Diagnostic Microbiology (~22) ---
    M = "Diagnostic Microbiology"

    add(
        id="bio-inoculum", word="inoculum", source=M,
        definition="the sample of microbes added to a medium to start a culture.",
        thai="หัวเชื้อตั้งต้น",
        example="A small inoculum was transferred into the broth and incubated overnight.",
        collocation="a small inoculum",
        family=["inoculum", "inoculate", "inoculation"],
        familyPrompt="_____ the plate with a sterile loop.",
        familyAnswer="Inoculate",
        hint="in = into + oculus = bud or eye → place a ‘bud’ of culture into fresh medium",
        paraphrase="the starter amount of microbes you put into a new culture",
        related="inoculum-isolate",
    )
    add(
        id="bio-virulence", word="virulence", source=M,
        definition="the degree to which a microbe can cause disease.",
        thai="ความรุนแรงในการก่อโรค",
        example="This strain has higher virulence than the laboratory strain.",
        collocation="higher virulence",
        family=["virulence", "virulent", "avirulent"],
        familyPrompt="The laboratory strain is relatively _____.",
        familyAnswer="avirulent",
        hint="from virus = poison or slime → how powerfully the organism can harm the host",
        paraphrase="how strongly a microbe can make someone or something ill",
    )
    add(
        id="bio-susceptibility", word="susceptibility", source=M,
        definition="how readily a microbe is affected by an antimicrobial, or how readily a host can become infected.",
        thai="ความไว (ต่อยาหรือต่อการติดเชื้อ)",
        example="Antimicrobial susceptibility testing showed that the isolate was resistant to penicillin.",
        collocation="susceptibility testing",
        family=["susceptibility", "susceptible", "susceptibilities"],
        familyPrompt="The isolate was _____ to gentamicin.",
        familyAnswer="susceptible",
        hint="susceptible = easily affected; in the lab this often means ‘will this drug work on this isolate?’",
        paraphrase="how easily a microbe is affected by a drug",
        related="sensitivity-specificity",
    )
    add(
        id="bio-commensal", word="commensal", source=M,
        definition="an organism that lives with a host, benefits from the host, and normally neither helps nor harms it.",
        thai="จุลินทรีย์ที่ได้ประโยชน์จากโฮสต์ โดยโฮสต์ไม่เป็นประโยชน์หรือโทษ",
        example="Many skin commensals can become opportunistic pathogens if the barrier is broken.",
        collocation="skin commensals",
        family=["commensal", "commensals", "commensalism"],
        hint="com = together + mensa = table → they ‘share the table’ with the host, usually without harming it",
        paraphrase="a normally harmless microbe that lives with the host",
        picture="none",
    )
    add(
        id="bio-fastidious", word="fastidious", source=M,
        definition="having very particular growth requirements and therefore hard to culture.",
        thai="เลี้ยงยาก / ต้องการสารอาหารจำเพาะ",
        example="Some fastidious pathogens grow only on enriched or specialised media.",
        collocation="fastidious pathogens",
        family=["fastidious", "fastidiously"],
        hint="a fastidious guest is hard to please — these microbes are equally hard to grow",
        paraphrase="picky about nutrients and therefore difficult to grow in the lab",
    )
    add(
        id="bio-haemolysis", word="haemolysis", source=M,
        definition="the breaking open of red blood cells, often seen as a clear or green zone around a colony on blood agar.",
        thai="การแตกของเม็ดเลือดแดง",
        example="Beta-haemolysis on blood agar helped to group the streptococci.",
        collocation="beta-haemolysis",
        family=["haemolysis", "haemolytic", "haemolysin"],
        familyPrompt="The isolate was strongly _____ on blood agar.",
        familyAnswer="haemolytic",
        hint="haemo = blood + lysis = breaking; Australian spelling keeps the ae",
        paraphrase="the bursting of red blood cells around a colony",
        picture="process", pictureId="haemolysis",
    )
    add(
        id="bio-titre", word="titre", source=M,
        definition="the concentration of a substance, such as antibody or virus, usually found by serial dilution.",
        thai="ค่าไทเทอร์ / ความเข้มข้นที่ได้จากเจือจางเป็นลำดับ",
        example="The antibody titre rose sharply after the second dose.",
        collocation="antibody titre",
        family=["titre", "titres"],
        hint="from French titre = a standard, or the fineness of gold — here, a standard measure of concentration; Australian spelling is titre, not titer",
        paraphrase="how concentrated an antibody or virus is, measured by dilution",
    )
    add(
        id="bio-colonisation", word="colonisation", source=M,
        definition="the establishment and growth of microbes on a surface or in a host, without necessarily causing disease.",
        thai="การเข้าอาศัยและเจริญบนพื้นผิวหรือในโฮสต์",
        example="Nasal colonisation with Staphylococcus aureus is common in healthy adults.",
        collocation="nasal colonisation",
        family=["colonisation", "colonise", "coloniser"],
        familyPrompt="The organism can _____ medical devices.",
        familyAnswer="colonise",
        hint="colony + -isation = the process of forming a living population on a site; Australian spelling uses s",
        paraphrase="microbes settling and growing on a site, not always causing illness",
        related="colonisation-contamination",
    )
    add(
        id="bio-opportunistic", word="opportunistic", source=M,
        definition="able to cause disease mainly when the host’s defences are weakened.",
        thai="ฉวยโอกาสก่อโรคเมื่อโฮสต์อ่อนแอ",
        example="Candida is an opportunistic pathogen in immunocompromised patients.",
        collocation="opportunistic pathogen",
        family=["opportunistic", "opportunist", "opportunity"],
        hint="it waits for an opportunity — illness appears mainly when defences are down",
        paraphrase="a microbe that causes disease mainly when the host is already weak",
    )
    add(
        id="bio-specimen", word="specimen", source=M,
        definition="a sample taken from a patient or the environment for laboratory testing.",
        thai="สิ่งส่งตรวจ / ตัวอย่างที่เก็บมาตรวจ",
        example="The sputum specimen was plated within two hours of collection.",
        collocation="sputum specimen",
        family=["specimen", "specimens"],
        hint="specere = to look → something collected so it can be looked at in the lab, not just any ‘sample’ in casual speech",
        paraphrase="the patient or environmental sample sent to the laboratory",
    )
    add(
        id="bio-aseptic", word="aseptic", source=M,
        definition="free from unwanted microbes, or done in a way that keeps them out.",
        thai="ปราศจากเชื้อปนเปื้อน / แบบปลอดเชื้อ",
        example="Aseptic technique is essential when plating clinical specimens.",
        collocation="aseptic technique",
        family=["aseptic", "asepsis"],
        hint="a = without + septic = rotten or infected → without contamination",
        paraphrase="done in a way that keeps unwanted microbes out",
        related="aseptic-contamination",
    )
    add(
        id="bio-isolate", word="isolate", source=M,
        definition="a pure culture obtained from a specimen, or the act of separating that organism from others.",
        thai="ไอโซเลต / แยกเชื้อให้บริสุทธิ์",
        example="The isolate was identified as Escherichia coli.",
        collocation="identify the isolate",
        family=["isolate", "isolation", "isolated"],
        familyPrompt="_____ of a pure culture took 48 hours.",
        familyAnswer="Isolation",
        hint="from Italian isola / Latin insula = island → set apart, like something on its own island",
        paraphrase="a pure culture taken out from a mixed sample",
        related="inoculum-isolate",
    )
    add(
        id="bio-serotype", word="serotype", source=M,
        definition="a group within a species that is distinguished by its surface antigens.",
        thai="ซีโรไทป์ / กลุ่มย่อยตามแอนติเจนพื้นผิว",
        example="Only some Salmonella serotypes are commonly linked to foodborne outbreaks.",
        collocation="Salmonella serotypes",
        family=["serotype", "serotyping", "serotyped"],
        familyPrompt="The isolate was _____ as Enteritidis.",
        familyAnswer="serotyped",
        hint="sero = serum + type = kind → typed by how it reacts with serum antibodies",
        paraphrase="a subtype defined by the antigens on the cell surface",
    )
    add(
        id="bio-facultative", word="facultative", source=M,
        definition="able to grow in more than one condition, especially both with and without oxygen.",
        thai="สามารถเจริญได้ทั้งมีและไม่มีออกซิเจน",
        example="Escherichia coli is a facultative anaerobe.",
        collocation="facultative anaerobe",
        family=["facultative"],
        hint="faculty = an ability → it has the ability to live either way, not only one way",
        paraphrase="able to grow with or without oxygen",
        related="facultative-anaerobe",
    )
    add(
        id="bio-enrichment", word="enrichment", source=M,
        definition="a culture step that favours growth of a target organism over others.",
        thai="การเพิ่มจำนวนเชื้อเป้าหมาย",
        example="An enrichment broth was used before plating for Salmonella.",
        collocation="enrichment broth",
        family=["enrichment", "enrich", "enriched"],
        familyPrompt="_____ media help fastidious organisms to grow.",
        familyAnswer="Enriched",
        hint="enrich = make richer → make conditions richer for the organism you want",
        paraphrase="a first culture step that helps the target microbe outgrow the others",
    )
    add(
        id="bio-selective-medium", word="selective medium", source=M,
        definition="a growth medium that allows some organisms to grow while suppressing others.",
        thai="อาหารเลี้ยงเชื้อแบบเลือก",
        example="MacConkey agar is a selective medium for Gram-negative enteric bacteria, and it also distinguishes lactose fermenters.",
        collocation="a selective medium",
        family=["selective medium", "selective", "selectivity"],
        hint="selective = it chooses — the medium chooses who may grow",
        paraphrase="a medium designed so that only certain microbes can grow",
    )
    add(
        id="bio-viable", word="viable", source=M,
        definition="alive and able to grow or reproduce.",
        thai="มีชีวิตและเจริญได้",
        example="Only viable cells form colonies on the plate, so the count is a viable count.",
        collocation="viable count",
        family=["viable", "viability", "non-viable"],
        familyPrompt="Heat treatment reduced _____ by two log units.",
        familyAnswer="viability",
        hint="vita = life → able to live and form a colony, not merely present as a cell body",
        paraphrase="alive enough to grow, not just present",
    )
    add(
        id="bio-anaerobe", word="anaerobe", source=M,
        definition="an organism that grows in the absence of oxygen; some are killed by oxygen.",
        thai="จุลินทรีย์ที่เจริญโดยไม่มีออกซิเจน",
        example="Strict anaerobes were incubated in an anaerobic jar.",
        collocation="strict anaerobes",
        family=["anaerobe", "anaerobic", "anaerobiosis"],
        familyPrompt="The culture was grown under _____ conditions.",
        familyAnswer="anaerobic",
        hint="an = without + aer = air + bios = life → lives without air",
        paraphrase="a microbe that grows without oxygen",
        related="facultative-anaerobe",
    )
    add(
        id="bio-assay", word="assay", source=M,
        definition="a laboratory test that measures the presence or amount of a substance or activity.",
        thai="การทดสอบวัดปริมาณหรือกิจกรรม",
        example="An enzyme-linked immunosorbent assay (ELISA) was used to detect toxin in the culture supernatant.",
        collocation="run an assay",
        family=["assay", "assayed", "assaying"],
        hint="from French ‘essayer’ = to try or test → a formal lab test, not a casual check",
        paraphrase="a lab test that measures how much of something is there",
    )
    add(
        id="bio-specificity", word="specificity", source=M,
        definition="the ability of a test to correctly identify those who do not have the condition (true negatives).",
        thai="ความจำเพาะของชุดตรวจ (ผลลบจริง)",
        example="The new test had high specificity, so false positives were rare.",
        collocation="high specificity",
        family=["specificity", "specific", "specifically"],
        hint="specific = narrowly aimed → it rarely says ‘yes’ when the answer is no",
        paraphrase="how well a test avoids false positives",
        related="sensitivity-specificity",
    )
    add(
        id="bio-sensitivity", word="sensitivity", source=M,
        definition="the ability of a test to correctly detect those who have the condition (true positives).",
        thai="ความไวของชุดตรวจ (ผลบวกจริง)",
        example="Low sensitivity means some true infections will be missed.",
        collocation="low sensitivity",
        family=["sensitivity", "sensitive"],
        hint="in diagnostics this is not the same as drug susceptibility — it is ‘does the test catch the true cases?’",
        paraphrase="how well a test catches the true positive cases",
        related="sensitivity-specificity",
    )
    add(
        id="bio-coagulase", word="coagulase", source=M,
        definition="a bacterial enzyme that clots plasma and is used to distinguish Staphylococcus aureus from many other staphylococci.",
        thai="เอนไซม์โคอะกูเลส",
        example="A positive coagulase test supported identification of Staphylococcus aureus.",
        collocation="coagulase test",
        family=["coagulase", "coagulase-positive", "coagulation"],
        hint="coagulate = clot → the enzyme that makes plasma clot",
        paraphrase="an enzyme that clots plasma, used in staph identification",
        related="coagulase-coagulation",
    )

    # --- Immunology (~22) ---
    I = "Immunology"

    add(
        id="bio-opsonisation", word="opsonisation", source=I,
        definition="coating a microbe so immune cells can engulf it more easily.",
        thai="การออปโซไนเซชัน (การเคลือบเชื้อให้ถูกกินได้ง่ายขึ้น)",
        example="Opsonisation of the bacteria helped the neutrophils engulf them.",
        collocation="opsonisation of bacteria",
        family=["opsonise", "opsonisation", "opsonin"],
        familyPrompt="An antibody can act as an _____.",
        familyAnswer="opsonin",
        hint="from Greek opson = relish or prepared food + -isation = the process of preparing the microbe to be ‘eaten’",
        paraphrase="the coating of a microbe that marks it for phagocytosis",
        picture="process", pictureId="opsonisation",
    )
    add(
        id="bio-cytokine", word="cytokine", source=I,
        definition="a soluble signalling protein that cells, especially immune cells, use to communicate.",
        thai="ไซโตไคน์ (สารสื่อของเซลล์ภูมิคุ้มกัน)",
        example="Macrophages release cytokines to recruit other immune cells to the infection site.",
        collocation="release cytokines",
        family=["cytokine", "cytokines", "cytokine storm"],
        hint="cyto = cell + kine = movement → a message that makes immune cells move or act",
        paraphrase="a chemical message sent between immune cells",
        related="cytokine-chemotaxis",
    )
    add(
        id="bio-epitope", word="epitope", source=I,
        definition="the small part of an antigen that is actually recognised by an antibody or a lymphocyte receptor.",
        thai="เอพิโทป / ส่วนของแอนติเจนที่ถูกจดจำ",
        example="Two antibodies can bind different epitopes on the same protein.",
        collocation="different epitopes",
        family=["epitope", "epitopes"],
        hint="epi = on the surface + tope = place → the exact place on the antigen that is recognised",
        paraphrase="the exact spot on an antigen that an antibody recognises",
    )
    add(
        id="bio-adjuvant", word="adjuvant", source=I,
        definition="a substance added to a vaccine to strengthen the immune response.",
        thai="สารเสริมฤทธิ์ในวัคซีน",
        example="Aluminium salts are widely used as vaccine adjuvants.",
        collocation="vaccine adjuvants",
        family=["adjuvant", "adjuvants"],
        hint="ad = to + juvant = help → a helper mixed into the vaccine",
        paraphrase="an extra ingredient that helps a vaccine work more strongly",
    )
    add(
        id="bio-complement", word="complement", source=I,
        definition="a set of blood proteins that helps antibodies and phagocytes clear microbes, including by punching holes in membranes.",
        thai="ระบบคอมพลีเมนต์",
        example="Complement activation can punch pores in a bacterial membrane.",
        collocation="complement activation",
        family=["complement", "complementary", "complementation"],
        hint="it complements (completes) the work of antibodies — a group of proteins, not a compliment",
        paraphrase="blood proteins that help finish the job of killing or clearing microbes",
    )
    add(
        id="bio-phagocytosis", word="phagocytosis", source=I,
        definition="the process by which a cell engulfs and usually destroys a particle such as a microbe.",
        thai="การกลืนกินอนุภาคโดยเซลล์",
        example="Opsonisation of the bacteria made them easier for macrophages to engulf by phagocytosis.",
        collocation="engulf by phagocytosis",
        family=["phagocytosis", "phagocyte", "phagocytic"],
        familyPrompt="Neutrophils are professional _____.",
        familyAnswer="phagocytes",
        hint="phago = eat + cyto = cell + -osis = process → the cell-eating process",
        paraphrase="a cell taking in and usually destroying a microbe",
        picture="process", pictureId="phagocytosis",
        related="opsonisation-phagocytosis",
    )
    add(
        id="bio-hypersensitivity", word="hypersensitivity", source=I,
        definition="an excessive or inappropriate immune response that causes tissue damage, as in allergy.",
        thai="ภาวะตอบสนองไวเกิน",
        example="Hay fever is a common type I hypersensitivity reaction.",
        collocation="type I hypersensitivity",
        family=["hypersensitivity", "hypersensitive"],
        hint="hyper = over + sensitivity → the immune system over-reacts and harms the body",
        paraphrase="an immune reaction that is too strong and damages tissue",
    )
    add(
        id="bio-immunoglobulin", word="immunoglobulin", source=I,
        definition="an antibody protein; the main classes are IgM, IgG, IgA, IgE and IgD.",
        thai="อิมมูโนโกลบูลิน / แอนติบอดี",
        example="IgG is the immunoglobulin class that crosses the placenta.",
        collocation="immunoglobulin class",
        family=["immunoglobulin", "immunoglobulins"],
        hint="immuno = immune + globulin = a globular protein → the formal name for an antibody",
        paraphrase="the formal name for an antibody protein",
        related="immunoglobulin-isotype",
    )
    add(
        id="bio-affinity", word="affinity", source=I,
        definition="the strength of binding between one binding site and its ligand, such as one antibody site and an epitope.",
        thai="ความแรงของการจับคู่หนึ่งตำแหน่ง",
        example="Affinity maturation produces antibodies that bind the antigen more tightly.",
        collocation="binding affinity",
        family=["affinity", "affinities"],
        hint="affinis = neighbouring or related → how tightly one site holds its partner; not the same as avidity",
        paraphrase="how tightly one binding site holds its target",
        related="affinity-avidity",
    )
    add(
        id="bio-tolerance", word="tolerance", source=I,
        definition="a state in which the immune system does not attack a particular antigen, especially a self antigen.",
        thai="ภาวะทนต่อแอนติเจน (โดยเฉพาะแอนติเจนของตนเอง)",
        example="Loss of immune tolerance to self antigens can lead to autoimmunity.",
        collocation="immune tolerance",
        family=["tolerance", "tolerant", "tolerise"],
        hint="tolerate = allow without reacting → the immune system ‘allows’ self antigens to pass",
        paraphrase="the immune system’s decision not to attack a particular antigen",
        related="tolerance-autoimmunity",
    )
    add(
        id="bio-autoimmunity", word="autoimmunity", source=I,
        definition="an immune response directed against the body’s own antigens.",
        thai="ภูมิคุ้มกันต่อต้านตนเอง",
        example="Type 1 diabetes is an example of organ-specific autoimmunity.",
        collocation="organ-specific autoimmunity",
        family=["autoimmunity", "autoimmune", "autoantigen"],
        hint="auto = self + immunity → immunity turned against the self",
        paraphrase="the immune system attacking the body’s own tissues",
        related="tolerance-autoimmunity",
    )
    add(
        id="bio-isotype", word="isotype", source=I,
        definition="the class or subclass of an antibody, determined by its heavy-chain constant region, such as IgM or IgG.",
        thai="ไอโซไทป์ / ชนิดของแอนติบอดี",
        example="Class switching changes the antibody isotype without changing its antigen specificity.",
        collocation="antibody isotype",
        family=["isotype", "isotypes", "isotype switching"],
        hint="iso = same kind + type → the class type of the antibody (IgM, IgG, and so on)",
        paraphrase="the class of an antibody, such as IgM or IgG",
        related="immunoglobulin-isotype",
    )
    add(
        id="bio-neutralisation", word="neutralisation", source=I,
        definition="the blocking of a toxin or a virus so that it can no longer have its harmful effect.",
        thai="การทำให้เป็นกลาง / ยับยั้งฤทธิ์เชื้อหรือสารพิษ",
        example="Neutralising antibodies prevent the virus from entering host cells.",
        collocation="neutralising antibodies",
        family=["neutralise", "neutralisation", "neutralising"],
        familyPrompt="The antiserum can _____ the toxin in vitro.",
        familyAnswer="neutralise",
        hint="neutral = cancel the effect + -isation; Australian spelling uses s",
        paraphrase="antibodies stopping a virus or toxin from doing harm",
    )
    add(
        id="bio-leucocyte", word="leucocyte", source=I,
        definition="a white blood cell; the group includes lymphocytes, neutrophils, monocytes and others.",
        thai="เม็ดเลือดขาว",
        example="The leucocyte count rises during many bacterial infections.",
        collocation="leucocyte count",
        family=["leucocyte", "leucocytes", "leucocytosis"],
        hint="leuco = white + cyte = cell; Australian spelling is leucocyte, not leukocyte",
        paraphrase="a white blood cell",
    )
    add(
        id="bio-antigen-presentation", word="antigen presentation", source=I,
        definition="the display of processed antigen on a cell surface, with MHC molecules, so that T cells can recognise it.",
        thai="การนำเสนอแอนติเจน",
        example="Dendritic cells are especially effective at antigen presentation to naive T cells.",
        collocation="antigen presentation to T cells",
        family=["antigen presentation", "antigen-presenting", "antigen-presenting cell"],
        hint="the cell ‘presents’ a piece of antigen on its surface, like holding up a sample for T cells to see",
        paraphrase="showing a processed piece of antigen on the cell surface to T cells",
        picture="process", pictureId="antigen-presentation",
    )
    add(
        id="bio-apoptosis", word="apoptosis", source=I,
        definition="programmed cell death in which a cell is dismantled neatly without causing inflammation.",
        thai="การตายของเซลล์แบบโปรแกรม",
        example="Unused lymphocytes are removed by apoptosis.",
        collocation="removed by apoptosis",
        family=["apoptosis", "apoptotic"],
        familyPrompt="_____ cells are cleared by phagocytes.",
        familyAnswer="Apoptotic",
        hint="from Greek ‘falling off’, like leaves — an orderly death, not messy bursting (necrosis)",
        paraphrase="planned, tidy cell death that does not inflame the tissue",
    )
    add(
        id="bio-innate", word="innate", source=I,
        definition="present from birth; the rapid, general arm of immunity that does not need prior exposure to a specific antigen.",
        thai="ภูมิคุ้มกันที่มีมาแต่กำเนิด / แบบไม่จำเพาะ",
        example="Neutrophils are part of the innate immune response.",
        collocation="innate immune response",
        family=["innate"],
        hint="innate = inborn → the defence you already have, before you meet a particular microbe",
        paraphrase="the fast, inborn arm of immunity",
        related="innate-adaptive",
    )
    add(
        id="bio-adaptive", word="adaptive", source=I,
        definition="the slower, antigen-specific arm of immunity that forms memory, involving T cells and B cells.",
        thai="ภูมิคุ้มกันแบบจำเพาะ / ที่ปรับตามแอนติเจน",
        example="Vaccination relies on the adaptive immune system to form memory.",
        collocation="adaptive immune system",
        family=["adaptive", "adapt", "adaptation"],
        hint="it adapts to the exact antigen and remembers it later",
        paraphrase="the specific arm of immunity that can remember an antigen",
        related="innate-adaptive",
    )
    add(
        id="bio-anergy", word="anergy", source=I,
        definition="a state in which a lymphocyte is alive but cannot respond to its antigen.",
        thai="ภาวะเซลล์ลิมโฟไซต์ไม่ตอบสนองต่อแอนติเจน",
        example="T-cell anergy is one mechanism of peripheral tolerance.",
        collocation="T-cell anergy",
        family=["anergy", "anergic"],
        familyPrompt="The lymphocytes became _____ after repeated stimulation without costimulation.",
        familyAnswer="anergic",
        hint="an = without + ergy = work or energy → the lymphocyte is ‘switched off’ and will not work",
        paraphrase="a lymphocyte that is present but unable to respond",
        related="tolerance-autoimmunity",
    )
    add(
        id="bio-monoclonal", word="monoclonal", source=I,
        definition="coming from a single clone of cells, so the antibodies all recognise the same epitope.",
        thai="โมโนโคลนัล (มาจากโคลนเดียว)",
        example="A monoclonal antibody was used to stain the target protein on the blot.",
        collocation="monoclonal antibody",
        family=["monoclonal", "clone", "polyclonal"],
        hint="mono = one + clonal = from a clone → one clone, one epitope",
        paraphrase="antibodies that all come from one clone and bind the same spot",
    )
    add(
        id="bio-chemotaxis", word="chemotaxis", source=I,
        definition="the movement of a cell towards or away from a chemical signal.",
        thai="การเคลื่อนที่เข้าหรือหนีจากสารเคมี",
        example="Neutrophils use chemotaxis to move towards the site of infection.",
        collocation="neutrophil chemotaxis",
        family=["chemotaxis", "chemotactic", "chemokine"],
        familyPrompt="The chemokine is a _____ signal for the cells.",
        familyAnswer="chemotactic",
        hint="chemo = chemical + taxis = arrangement or movement → movement guided by a chemical",
        paraphrase="a cell moving towards a chemical signal",
        related="cytokine-chemotaxis",
    )
    add(
        id="bio-attenuation", word="attenuation", source=I,
        definition="the weakening of a pathogen so that it can be used in a live vaccine without causing full disease.",
        thai="การทำเชื้อให้โรคอ่อนลง (ใช้ทำวัคซีน)",
        example="The measles vaccine uses an attenuated live virus.",
        collocation="attenuated live virus",
        family=["attenuate", "attenuation", "attenuated"],
        familyPrompt="Live vaccines are made by _____ of the wild-type organism.",
        familyAnswer="attenuation",
        hint="the same root as formal ‘attenuate’ (make thinner or weaker) — here, a pathogen is weakened for a vaccine",
        paraphrase="weakening a microbe so it can be used safely as a live vaccine",
        related="attenuate-inhibit",
    )

    # --- Plant and Animal Biology (~22) ---
    P = "Plant and Animal Biology"

    add(
        id="bio-transpiration", word="transpiration", source=P,
        definition="the loss of water vapour from a plant, mainly through its leaves.",
        thai="การคายน้ำ",
        example="High temperatures increased transpiration from the leaves.",
        collocation="increased transpiration",
        family=["transpiration", "transpire", "transpirational"],
        familyPrompt="Water _____ through the stomata when they are open.",
        familyAnswer="transpires",
        hint="trans = across + spire = breathe → water vapour moves out as the plant ‘breathes’",
        paraphrase="water vapour leaving the plant, mainly through the leaves",
        picture="process", pictureId="transpiration",
        related="transpiration-stomata",
    )
    add(
        id="bio-meristem", word="meristem", source=P,
        definition="a region of undifferentiated plant cells that can still divide and form new tissues.",
        thai="เนื้อเยื่อเจริญ",
        example="The apical meristem at the shoot tip produces new stem and leaf tissue.",
        collocation="apical meristem",
        family=["meristem", "meristematic"],
        familyPrompt="_____ tissue remains able to divide.",
        familyAnswer="Meristematic",
        hint="from Greek merizein = to divide → the plant’s dividing zone",
        paraphrase="the growing tip or zone where plant cells still divide",
        picture="object", pictureId="meristem",
    )
    add(
        id="bio-osmoregulation", word="osmoregulation", source=P,
        definition="the control of water and solute balance in an organism.",
        thai="การควบคุมสมดุลน้ำและสารละลาย",
        example="The kidneys play a central role in osmoregulation in mammals.",
        collocation="osmoregulation in mammals",
        family=["osmoregulation", "osmoregulatory", "osmosis"],
        hint="osmo = pushing or osmotic water movement + regulation = control",
        paraphrase="keeping the body’s water and dissolved salts in balance",
        related="osmoregulation-homeostasis",
    )
    add(
        id="bio-stomata", word="stomata", source=P,
        definition="the pores, mainly on leaves, through which gases and water vapour are exchanged. The singular is stoma.",
        thai="ปากใบ",
        example="The stomata close at night in many plants, reducing water loss.",
        collocation="stomata close",
        family=["stoma", "stomata", "stomatal"],
        familyPrompt="_____ conductance falls when the plant is drought-stressed.",
        familyAnswer="Stomatal",
        hint="stoma = mouth → the leaf’s ‘mouths’; one stoma, many stomata",
        paraphrase="the tiny pores on a leaf that let gases and water vapour in and out",
        picture="object", pictureId="stomata",
        related="transpiration-stomata",
    )
    add(
        id="bio-homeostasis", word="homeostasis", source=P,
        definition="the maintenance of a stable internal environment despite external change.",
        thai="ภาวะคงตัวภายในร่างกาย",
        example="Blood pH is held within a narrow range by homeostasis.",
        collocation="maintain homeostasis",
        family=["homeostasis", "homeostatic"],
        familyPrompt="This is a _____ response to a rise in temperature.",
        familyAnswer="homeostatic",
        hint="homeo = similar or stable + stasis = standing still → staying nearly the same inside",
        paraphrase="keeping the internal conditions of the body steady",
        related="osmoregulation-homeostasis",
    )
    add(
        id="bio-xylem", word="xylem", source=P,
        definition="the plant tissue that transports water and dissolved minerals from the roots upwards, and also provides support.",
        thai="ไซเลม / ท่อลำเลียงน้ำ",
        example="Water is pulled up the xylem during transpiration.",
        collocation="up the xylem",
        family=["xylem"],
        hint="from Greek xylon = wood — the woody, water-carrying tissue",
        paraphrase="the tubes that carry water up the plant",
        picture="object", pictureId="xylem-phloem",
        related="xylem-phloem",
    )
    add(
        id="bio-phloem", word="phloem", source=P,
        definition="the plant tissue that transports sugars and other organic solutes around the plant.",
        thai="โฟลเอ็ม / ท่อลำเลียงอาหาร",
        example="Sucrose is loaded into the phloem in the leaves.",
        collocation="loaded into the phloem",
        family=["phloem"],
        hint="from Greek phloos = bark — the sugar-carrying tissue, usually just outside the xylem",
        paraphrase="the tubes that carry sugars around the plant",
        picture="object", pictureId="xylem-phloem",
        related="xylem-phloem",
    )
    add(
        id="bio-photoperiod", word="photoperiod", source=P,
        definition="the length of the light period in a day, which many plants use as a cue for flowering or other development.",
        thai="ช่วงแสงในรอบวัน",
        example="Some short-day plants flower only when the photoperiod falls below a critical length.",
        collocation="critical photoperiod",
        family=["photoperiod", "photoperiodic"],
        familyPrompt="Flowering in this species is under _____ control.",
        familyAnswer="photoperiodic",
        hint="photo = light + period = length of time → how long the day (or night) lasts",
        paraphrase="the length of daylight that can trigger flowering or other changes",
    )
    add(
        id="bio-turgor", word="turgor", source=P,
        definition="the pressure of water inside a plant cell that presses the membrane against the wall and keeps the tissue firm.",
        thai="แรงดันเต่งของเซลล์พืช",
        example="Loss of turgor makes the leaves wilt.",
        collocation="loss of turgor",
        family=["turgor", "turgid"],
        familyPrompt="Well-watered cells become _____.",
        familyAnswer="turgid",
        hint="turgere = to swell → the swelling pressure that keeps a leaf crisp",
        paraphrase="the water pressure that keeps plant cells firm",
        related="turgor-cuticle",
    )
    add(
        id="bio-auxin", word="auxin", source=P,
        definition="a plant hormone that, among other effects, promotes cell elongation and is involved in phototropism.",
        thai="ออกซิน (ฮอร์โมนพืช)",
        example="Uneven auxin distribution causes the shoot to bend towards the light.",
        collocation="auxin distribution",
        family=["auxin", "auxins"],
        hint="from Greek auxein = to grow → a growth hormone in plants",
        paraphrase="a plant hormone that helps shoots elongate and bend towards light",
        related="auxin-tropism",
    )
    add(
        id="bio-cambium", word="cambium", source=P,
        definition="a thin layer of meristematic tissue that produces new xylem and phloem, and so allows stems and roots to thicken.",
        thai="แคมเบียม / ชั้นเนื้อเยื่อเจริญที่ทำให้ลำต้นโตขึ้น",
        example="The vascular cambium lays down new xylem towards the inside of the stem.",
        collocation="vascular cambium",
        family=["cambium", "cambia"],
        hint="think of a thin ‘changing layer’ between xylem and phloem that adds new tissue each season",
        paraphrase="the dividing layer that adds new xylem and phloem and thickens a stem",
        related="meristem-cambium",
    )
    add(
        id="bio-lignification", word="lignification", source=P,
        definition="the depositing of lignin in cell walls, which stiffens and waterproofs them.",
        thai="การสะสมลิกนินในผนังเซลล์",
        example="Lignification of xylem vessels allows them to withstand the tension of the transpiration stream.",
        collocation="lignification of xylem",
        family=["lignification", "lignin", "lignified"],
        familyPrompt="_____ cells give the stem its rigidity.",
        familyAnswer="Lignified",
        hint="lignum = wood → making the wall more wood-like and stiff",
        paraphrase="the stiffening of plant cell walls with lignin",
    )
    add(
        id="bio-diploid", word="diploid", source=P,
        definition="having two sets of chromosomes, usually written as 2n.",
        thai="ดิพลอยด์ / มีโครโมโซมสองชุด",
        example="Most animal body cells are diploid, whereas gametes are haploid.",
        collocation="diploid body cells",
        family=["diploid", "diploidy"],
        hint="di = two + ploid = sets of chromosomes → two complete sets",
        paraphrase="having two sets of chromosomes",
        related="diploid-gamete",
    )
    add(
        id="bio-gamete", word="gamete", source=P,
        definition="a haploid sex cell, such as a sperm, egg, or pollen nucleus, that fuses at fertilisation.",
        thai="เซลล์สืบพันธุ์ (แกมีต)",
        example="Fusion of two gametes restores the diploid number.",
        collocation="fusion of gametes",
        family=["gamete", "gametes", "gametogenesis"],
        hint="from Greek gamein = to marry → the cells that join at fertilisation",
        paraphrase="a sex cell with one set of chromosomes",
        related="diploid-gamete",
    )
    add(
        id="bio-morphology", word="morphology", source=P,
        definition="the form and structure of an organism or a part of it.",
        thai="รูปร่างลักษณะทางโครงสร้าง",
        example="Colony morphology was recorded as colour, edge and elevation.",
        collocation="colony morphology",
        family=["morphology", "morphological", "morphologically"],
        familyPrompt="The two species are _____ distinct.",
        familyAnswer="morphologically",
        hint="morph = form + -ology = the study of → what it looks like in structure, not just in chemistry",
        paraphrase="the shape and structure of an organism or a part",
    )
    add(
        id="bio-sessile", word="sessile", source=P,
        definition="fixed in one place and not able to move around; in plants, also attached directly without a stalk.",
        thai="ยึดที่ / ไม่มีก้าน",
        example="Adult sponges are sessile, but their larvae can swim.",
        collocation="sessile adults",
        family=["sessile"],
        hint="sedere = to sit → it sits in one place; a sessile leaf also ‘sits’ on the stem with no petiole",
        paraphrase="fixed in place, not free to move (or, for a leaf, with no stalk)",
    )
    add(
        id="bio-mutualism", word="mutualism", source=P,
        definition="a close relationship between two species in which both benefit.",
        thai="ภาวะได้ประโยชน์ร่วมกัน",
        example="The relationship between legumes and nitrogen-fixing bacteria is a classic mutualism.",
        collocation="a classic mutualism",
        family=["mutualism", "mutualistic", "mutualist"],
        familyPrompt="This is a _____ relationship: both partners gain.",
        familyAnswer="mutualistic",
        hint="mutual = both sides → both partners gain, unlike parasitism",
        paraphrase="a partnership in which both species benefit",
    )
    add(
        id="bio-tropism", word="tropism", source=P,
        definition="a directional growth response of a plant towards or away from a stimulus, such as light or gravity.",
        thai="การเบนเจริญเข้าหรือหนีสิ่งเร้า",
        example="Phototropism is a tropism in which the shoot grows towards light.",
        collocation="a tropism towards light",
        family=["tropism", "phototropism", "gravitropism"],
        hint="trope = a turning → the plant turns its growth towards or away from the cue",
        paraphrase="a plant growing towards or away from a cue such as light",
        related="auxin-tropism",
    )
    add(
        id="bio-translocation", word="translocation", source=P,
        definition="the movement of sugars and other organic solutes through the phloem.",
        thai="การลำเลียงสารอาหารในโฟลเอ็ม",
        example="Translocation in the phloem can move sugars from leaves to developing fruits.",
        collocation="translocation in the phloem",
        family=["translocation", "translocate", "translocated"],
        hint="trans = across + location = place → moving solutes from one place in the plant to another",
        paraphrase="the transport of sugars through the phloem",
        related="xylem-phloem",
    )
    add(
        id="bio-cuticle", word="cuticle", source=P,
        definition="a waxy layer on the outer surface of a leaf or stem that reduces water loss.",
        thai="ชั้นคิวติเคิล / ชั้นขี้ผึ้งที่ผิวใบ",
        example="A thick cuticle is common in plants adapted to dry habitats.",
        collocation="a thick cuticle",
        family=["cuticle", "cuticular"],
        hint="cutis = skin → a thin ‘skin’ of wax on the leaf",
        paraphrase="the waxy skin on a leaf that cuts down water loss",
        picture="object", pictureId="cuticle",
        related="turgor-cuticle",
    )
    add(
        id="bio-mesophyll", word="mesophyll", source=P,
        definition="the inner photosynthetic tissue of a leaf, between the upper and lower epidermis.",
        thai="เนื้อเยื่อมีโซฟิลล์ในใบ",
        example="Most chloroplasts in the leaf are found in the mesophyll.",
        collocation="leaf mesophyll",
        family=["mesophyll"],
        hint="meso = middle + phyll = leaf → the middle tissue of the leaf, where most photosynthesis happens",
        paraphrase="the middle, photosynthetic tissue inside a leaf",
        picture="object", pictureId="mesophyll",
    )
    add(
        id="bio-abscission", word="abscission", source=P,
        definition="the controlled shedding of a plant part, such as a leaf, flower, or fruit.",
        thai="การหลุดร่วงของส่วนต่าง ๆ ของพืช",
        example="Leaf abscission in autumn is preceded by the formation of an abscission zone at the petiole base.",
        collocation="leaf abscission",
        family=["abscission", "abscise", "abscission zone"],
        hint="ab = away + scission = cutting → the plant cuts a part away in a controlled way",
        paraphrase="the planned dropping of a leaf, flower, or fruit",
    )

    return cards
