#!/usr/bin/env python3
"""Prepared wrong-POS family-form explanations for the meaning-to-word challenge.

Each entry is a typed family member whose part of speech differs from the
headword as used in the card definition. Inflections of the same word and POS
(e.g. calculated / calculates for calculate) are not listed here; the existing
ending rule still counts those as correct. Explanations are short, plain English.
"""

_V = "but the clue starts with 'to', so it asks for a verb. Answer:"
_N = "but the clue asks for a noun. Answer:"
_A = "but the clue asks for an adjective. Answer:"
_D = "but the clue asks for an adverb. Answer:"


def _e(form, pos, meaning, clause, head):
    return f"{form} is {pos} ({meaning}), {clause} {head}"


FORM_SLIPS: dict[str, dict[str, str]] = {
    # ----- formal verbs -----
    "formal-postpone": {
        "postponement": _e("postponement", "a noun", "a delay until later", _V, "postpone"),
    },
    "formal-investigate": {
        "investigation": _e("investigation", "a noun", "a careful search for the facts", _V, "investigate"),
        "investigative": _e("investigative", "an adjective", "related to looking into the facts", _V, "investigate"),
    },
    "formal-continue": {
        "continuation": _e("continuation", "a noun", "the act of going on", _V, "continue"),
    },
    "formal-establish": {
        "establishment": _e("establishment", "a noun", "the act of setting something up", _V, "establish"),
    },
    "formal-require": {
        "requirement": _e("requirement", "a noun", "something that is needed", _V, "require"),
    },
    "formal-provide": {
        "provision": _e("provision", "a noun", "the act of supplying something needed", _V, "provide"),
    },
    "formal-demonstrate": {
        "demonstration": _e("demonstration", "a noun", "a clear showing of something", _V, "demonstrate"),
        "demonstrable": _e("demonstrable", "an adjective", "able to be shown clearly", _V, "demonstrate"),
    },
    "formal-examine": {
        "examination": _e("examination", "a noun", "a careful look at something", _V, "examine"),
    },
    "formal-consider": {
        "consideration": _e("consideration", "a noun", "careful thought", _V, "consider"),
        "considerable": _e("considerable", "an adjective", "fairly large", _V, "consider"),
    },
    "formal-discuss": {
        "discussion": _e("discussion", "a noun", "a reasoned talk about a topic", _V, "discuss"),
    },
    "formal-determine": {
        "determination": _e("determination", "a noun", "the act of finding something out exactly", _V, "determine"),
    },
    "formal-indicate": {
        "indication": _e("indication", "a noun", "a sign or piece of evidence", _V, "indicate"),
        "indicator": _e("indicator", "a noun", "something that points to a result", _V, "indicate"),
    },
    "formal-propose": {
        "proposal": _e("proposal", "a noun", "a plan or idea put forward", _V, "propose"),
    },
    "formal-eliminate": {
        "elimination": _e("elimination", "a noun", "the act of removing something completely", _V, "eliminate"),
    },
    "formal-maintain": {
        "maintenance": _e("maintenance", "a noun", "the act of keeping something at the same level", _V, "maintain"),
    },
    "formal-constitute": {
        "constituent": _e("constituent", "a noun or adjective", "a part that makes up a whole", _V, "constitute"),
        "constitution": _e("constitution", "a noun", "the way something is made up", _V, "constitute"),
    },
    "formal-calculate": {
        "calculation": _e("calculation", "a noun", "the act of calculating", _V, "calculate"),
    },
    "formal-utilise": {
        "utilisation": _e("utilisation", "a noun", "the act of making use of something", _V, "utilise"),
    },
    "formal-commence": {
        "commencement": _e("commencement", "a noun", "the start of something", _V, "commence"),
    },
    "formal-conclude": {
        "conclusion": _e("conclusion", "a noun", "an ending, or a decision reached after reasoning", _V, "conclude"),
        "conclusive": _e("conclusive", "an adjective", "clear enough to settle the question", _V, "conclude"),
    },
    "formal-assess": {
        "assessment": _e("assessment", "a noun", "a judgement of how good, serious, or large something is", _V, "assess"),
    },
    "formal-analyse": {
        "analysis": _e("analysis", "a noun", "a study of something by breaking it into parts", _V, "analyse"),
        "analytical": _e("analytical", "an adjective", "related to breaking something into parts to understand it", _V, "analyse"),
    },
    "formal-attenuate": {
        "attenuation": _e("attenuation", "a noun", "the act of weakening something", _V, "attenuate"),
    },
    "formal-inhibit": {
        "inhibition": _e("inhibition", "a noun", "the act of slowing or holding back a process", _V, "inhibit"),
        "inhibitor": _e("inhibitor", "a noun", "something that slows or holds back a process", _V, "inhibit"),
    },
    "formal-facilitate": {
        "facilitation": _e("facilitation", "a noun", "the act of making a process easier", _V, "facilitate"),
        "facilitator": _e("facilitator", "a noun", "a person or thing that makes a process easier", _V, "facilitate"),
    },
    "formal-enhance": {
        "enhancement": _e("enhancement", "a noun", "an improvement in quality, amount, or strength", _V, "enhance"),
    },
    "formal-omit": {
        "omission": _e("omission", "a noun", "something left out", _V, "omit"),
    },
    "formal-precede": {
        "precedent": _e("precedent", "a noun", "something that came before and can be used as a guide", _V, "precede"),
    },
    "formal-exceed": {
        "excess": _e("excess", "a noun", "an amount that goes beyond a limit", _V, "exceed"),
        "excessive": _e("excessive", "an adjective", "more than is needed or allowed", _V, "exceed"),
    },
    "formal-restrict": {
        "restriction": _e("restriction", "a noun", "a limit on what can happen", _V, "restrict"),
    },
    "formal-acquire": {
        "acquisition": _e("acquisition", "a noun", "the act of gaining something", _V, "acquire"),
    },
    "formal-derive": {
        "derivation": _e("derivation", "a noun", "the act of obtaining something from a source", _V, "derive"),
        "derivative": _e("derivative", "a noun or adjective", "something obtained from a source", _V, "derive"),
    },
    "formal-illustrate": {
        "illustration": _e("illustration", "a noun", "an example or figure that makes a point clearer", _V, "illustrate"),
        "illustrative": _e("illustrative", "an adjective", "used to make a point clearer", _V, "illustrate"),
    },
    "formal-emphasise": {
        "emphasis": _e("emphasis", "a noun", "special importance given to something", _V, "emphasise"),
        "emphatic": _e("emphatic", "an adjective", "said or done with special force", _V, "emphasise"),
    },
    "formal-clarify": {
        "clarification": _e("clarification", "a noun", "the act of making something easier to understand", _V, "clarify"),
        "clear": _e("clear", "an adjective", "easy to understand", _V, "clarify"),
    },
    "formal-interpret": {
        "interpretation": _e("interpretation", "a noun", "an explanation of the meaning", _V, "interpret"),
    },
    "formal-predict": {
        "prediction": _e("prediction", "a noun", "a statement about what is likely to happen", _V, "predict"),
        "predictable": _e("predictable", "an adjective", "easy to say in advance", _V, "predict"),
    },
    "formal-confirm": {
        "confirmation": _e("confirmation", "a noun", "the act of showing that something is true", _V, "confirm"),
    },
    "formal-distinguish": {
        "distinction": _e("distinction", "a noun", "a difference between things", _V, "distinguish"),
        "distinct": _e("distinct", "an adjective", "clearly different", _V, "distinguish"),
    },
    "formal-identify": {
        "identification": _e("identification", "a noun", "the act of recognising what something is", _V, "identify"),
        "identifiable": _e("identifiable", "an adjective", "able to be recognised", _V, "identify"),
    },
    "formal-summarise": {
        "summary": _e("summary", "a noun", "a short account of the main points", _V, "summarise"),
    },
    "formal-substitute": {
        "substitution": _e("substitution", "a noun", "the act of using one thing in place of another", _V, "substitute"),
    },
    "formal-compensate": {
        "compensation": _e("compensation", "a noun", "something that makes up for a loss or difference", _V, "compensate"),
        "compensatory": _e("compensatory", "an adjective", "used to make up for a loss or difference", _V, "compensate"),
    },
    "formal-contribute": {
        "contribution": _e("contribution", "a noun", "a part added to a whole, or help in causing something", _V, "contribute"),
        "contributor": _e("contributor", "a noun", "a person or thing that helps to cause something", _V, "contribute"),
    },
    "formal-fluctuate": {
        "fluctuation": _e("fluctuation", "a noun", "an irregular rise and fall", _V, "fluctuate"),
    },
    "formal-allocate": {
        "allocation": _e("allocation", "a noun", "the act of setting something aside for a purpose", _V, "allocate"),
    },
    "formal-compile": {
        "compilation": _e("compilation", "a noun", "a collection of information organised in one place", _V, "compile"),
    },
    "formal-extract": {
        "extraction": _e("extraction", "a noun", "the act of taking something out", _V, "extract"),
        "extractable": _e("extractable", "an adjective", "able to be taken out", _V, "extract"),
    },
    "formal-infer": {
        "inference": _e("inference", "a noun", "a conclusion reached from evidence", _V, "infer"),
    },
    "formal-justify": {
        "justification": _e("justification", "a noun", "a good reason for a choice or claim", _V, "justify"),
    },
    "formal-modify": {
        "modification": _e("modification", "a noun", "a small change, usually to improve something", _V, "modify"),
    },
    "formal-minimise": {
        "minimum": _e("minimum", "a noun", "the smallest possible amount", _V, "minimise"),
        "minimal": _e("minimal", "an adjective", "as small as possible", _V, "minimise"),
    },
    "formal-verify": {
        "verification": _e("verification", "a noun", "a check that something is accurate or true", _V, "verify"),
    },
    "formal-transform": {
        "transformation": _e("transformation", "a noun", "a thorough change in form or nature", _V, "transform"),
    },
    "formal-submit": {
        "submission": _e("submission", "a noun", "the act of handing something in formally", _V, "submit"),
    },
    "formal-restore": {
        "restoration": _e("restoration", "a noun", "the act of returning something to an earlier state", _V, "restore"),
    },
    "formal-prohibit": {
        "prohibition": _e("prohibition", "a noun", "an official ban", _V, "prohibit"),
    },
    "formal-intervene": {
        "intervention": _e("intervention", "a noun", "the act of stepping in to change a situation", _V, "intervene"),
    },
    "formal-reveal": {
        "revelation": _e("revelation", "a noun", "something hidden that is now made known", _V, "reveal"),
    },
    "formal-exclude": {
        "exclusion": _e("exclusion", "a noun", "the act of leaving something out", _V, "exclude"),
        "exclusive": _e("exclusive", "an adjective", "leaving others out, or limited to one group", _V, "exclude"),
    },
    # ----- formal adverbs -----
    "formal-approximately": {
        "approximate": _e("approximate", "an adjective or verb", "roughly correct, or to estimate", _D, "approximately"),
        "approximation": _e("approximation", "a noun", "a value that is close but not exact", _D, "approximately"),
    },
    "formal-consequently": {
        "consequence": _e("consequence", "a noun", "a result", _D, "consequently"),
        "consequent": _e("consequent", "an adjective", "following as a result", _D, "consequently"),
    },
    # ----- formal adjectives -----
    "formal-sufficient": {
        "sufficiently": _e("sufficiently", "an adverb", "enough", _A, "sufficient"),
        "sufficiency": _e("sufficiency", "a noun", "the state of being enough", _A, "sufficient"),
    },
    "formal-significant": {
        "significance": _e("significance", "a noun", "importance", _A, "significant"),
        "significantly": _e("significantly", "an adverb", "in an important or large enough way", _A, "significant"),
    },
    "formal-subsequent": {
        "subsequently": _e("subsequently", "an adverb", "afterwards / later", _A, "subsequent"),
    },
    "formal-prior": {
        "priority": _e("priority", "a noun", "something treated as more important", _A, "prior"),
        "prioritise": _e("prioritise", "a verb", "to rank by importance", _A, "prior"),
    },
    "formal-initial": {
        "initially": _e("initially", "an adverb", "at the beginning", _A, "initial"),
        "initiate": _e("initiate", "a verb", "to start", _A, "initial"),
    },
    "formal-substantial": {
        "substantially": _e("substantially", "an adverb", "to a fairly large degree", _A, "substantial"),
    },
    "formal-essential": {
        "essentially": _e("essentially", "an adverb", "in the most basic way", _A, "essential"),
        "essence": _e("essence", "a noun", "the most important or basic part", _A, "essential"),
    },
    "formal-inherent": {
        "inherently": _e("inherently", "an adverb", "as a natural part of something", _A, "inherent"),
    },
    "formal-consistent": {
        "consistency": _e("consistency", "a noun", "the quality of not changing, or of agreeing", _A, "consistent"),
        "consistently": _e("consistently", "an adverb", "in a way that does not change", _A, "consistent"),
    },
    "formal-relevant": {
        "relevance": _e("relevance", "a noun", "a close connection to the topic", _A, "relevant"),
    },
    "formal-valid": {
        "validity": _e("validity", "a noun", "the quality of being based on sound reasons", _A, "valid"),
        "validate": _e("validate", "a verb", "to show that something is sound or acceptable", _A, "valid"),
    },
    "formal-reliable": {
        "reliability": _e("reliability", "a noun", "the quality of giving consistent results", _A, "reliable"),
        "reliably": _e("reliably", "an adverb", "in a consistent, dependable way", _A, "reliable"),
    },
    "formal-negligible": {
        "negligibly": _e("negligibly", "an adverb", "so little that it can be ignored", _A, "negligible"),
    },
    "formal-tentative": {
        "tentatively": _e("tentatively", "an adverb", "in a careful, not-yet-certain way", _A, "tentative"),
        "tentativeness": _e("tentativeness", "a noun", "the quality of not yet being definite", _A, "tentative"),
    },
    "formal-explicit": {
        "explicitly": _e("explicitly", "an adverb", "clearly and directly", _A, "explicit"),
        "explicitness": _e("explicitness", "a noun", "the quality of being stated clearly", _A, "explicit"),
    },
    "formal-implicit": {
        "implicitly": _e("implicitly", "an adverb", "in a way that is suggested, not stated directly", _A, "implicit"),
        "implication": _e("implication", "a noun", "a meaning that follows, even if it is not stated", _A, "implicit"),
    },
    "formal-residual": {
        "residue": _e("residue", "a noun", "what is left after the main part is removed", _A, "residual"),
        "residually": _e("residually", "an adverb", "as a leftover amount", _A, "residual"),
    },
    "formal-predominant": {
        "predominantly": _e("predominantly", "an adverb", "mainly / for the most part", _A, "predominant"),
        "predominance": _e("predominance", "a noun", "the state of being the most common or important", _A, "predominant"),
    },
    "formal-conventional": {
        "conventionally": _e("conventionally", "an adverb", "in the usual accepted way", _A, "conventional"),
        "convention": _e("convention", "a noun", "the usual accepted way of doing something", _A, "conventional"),
    },
    "formal-novel": {
        "novelty": _e("novelty", "a noun", "the quality of being new and different", _A, "novel"),
        "novelly": _e("novelly", "an adverb", "in a new and different way", _A, "novel"),
    },
    # ----- formal nouns -----
    "formal-discrepancy": {
        "discrepant": _e("discrepant", "an adjective", "not matching", _N, "discrepancy"),
    },
    "formal-hypothesis": {
        "hypothesise": _e("hypothesise", "a verb", "to suggest an explanation that can be tested", _N, "hypothesis"),
    },
    "formal-implication": {
        "imply": _e("imply", "a verb", "to suggest a meaning without stating it directly", _N, "implication"),
        "implied": _e("implied", "a verb or adjective", "suggested but not stated directly", _N, "implication"),
    },
    "formal-limitation": {
        "limit": _e("limit", "a verb or noun", "to keep within a bound, or the bound itself", _N, "limitation"),
        "limited": _e("limited", "an adjective or verb", "kept within bounds", _N, "limitation"),
    },
    "formal-methodology": {
        "methodological": _e("methodological", "an adjective", "related to the system of methods in a study", _N, "methodology"),
    },
    "formal-phenomenon": {
        "phenomenal": _e("phenomenal", "an adjective", "related to something observed, or remarkable", _N, "phenomenon"),
    },
    "formal-variable": {
        "vary": _e("vary", "a verb", "to change", _N, "variable"),
    },
    # ----- bio -----
    "bio-inoculum": {
        "inoculate": _e("inoculate", "a verb", "to add microbes to start a culture", _N, "inoculum"),
    },
    "bio-virulence": {
        "virulent": _e("virulent", "an adjective", "able to cause severe disease", _N, "virulence"),
        "avirulent": _e("avirulent", "an adjective", "not able to cause disease", _N, "virulence"),
    },
    "bio-susceptibility": {
        "susceptible": _e("susceptible", "an adjective", "easily affected or infected", _N, "susceptibility"),
    },
    "bio-fastidious": {
        "fastidiously": _e("fastidiously", "an adverb", "in a way that needs very particular conditions", _A, "fastidious"),
    },
    "bio-haemolysis": {
        "haemolytic": _e("haemolytic", "an adjective", "able to break open red blood cells", _N, "haemolysis"),
    },
    "bio-colonisation": {
        "colonise": _e("colonise", "a verb", "to settle and grow on a surface or in a host", _N, "colonisation"),
    },
    "bio-opportunistic": {
        "opportunist": _e("opportunist", "a noun", "a microbe that takes advantage when defences are weak", _A, "opportunistic"),
    },
    "bio-aseptic": {
        "asepsis": _e("asepsis", "a noun", "the state of being free from unwanted microbes", _A, "aseptic"),
    },
    "bio-enrichment": {
        "enrich": _e("enrich", "a verb", "to favour growth of a target organism", _N, "enrichment"),
        "enriched": _e("enriched", "a verb or adjective", "treated so that a target organism grows better", _N, "enrichment"),
    },
    "bio-selective-medium": {
        "selective": _e("selective", "an adjective", "allowing some organisms to grow while suppressing others", _N, "selective medium"),
    },
    "bio-viable": {
        "viability": _e("viability", "a noun", "the ability to stay alive and grow", _A, "viable"),
    },
    "bio-anaerobe": {
        "anaerobic": _e("anaerobic", "an adjective", "able to grow without oxygen", _N, "anaerobe"),
    },
    "bio-specificity": {
        "specific": _e("specific", "an adjective", "exactly matching the intended target", _N, "specificity"),
        "specifically": _e("specifically", "an adverb", "in an exact or targeted way", _N, "specificity"),
    },
    "bio-sensitivity": {
        "sensitive": _e("sensitive", "an adjective", "able to detect those who have the condition", _N, "sensitivity"),
    },
    "bio-coagulase": {
        "coagulase-positive": _e("coagulase-positive", "an adjective", "giving a positive coagulase test", _N, "coagulase"),
    },
    "bio-opsonisation": {
        "opsonise": _e("opsonise", "a verb", "to coat a microbe so immune cells can engulf it more easily", _N, "opsonisation"),
    },
    "bio-complement": {
        "complementary": _e("complementary", "an adjective", "related to the complement system, or completing something", _N, "complement"),
    },
    "bio-phagocytosis": {
        "phagocytic": _e("phagocytic", "an adjective", "related to cells engulfing particles", _N, "phagocytosis"),
    },
    "bio-hypersensitivity": {
        "hypersensitive": _e("hypersensitive", "an adjective", "reacting too strongly, as in allergy", _N, "hypersensitivity"),
    },
    "bio-tolerance": {
        "tolerant": _e("tolerant", "an adjective", "not attacking a particular antigen", _N, "tolerance"),
        "tolerise": _e("tolerise", "a verb", "to make the immune system not attack an antigen", _N, "tolerance"),
    },
    "bio-autoimmunity": {
        "autoimmune": _e("autoimmune", "an adjective", "directed against the body's own antigens", _N, "autoimmunity"),
    },
    "bio-neutralisation": {
        "neutralise": _e("neutralise", "a verb", "to block a toxin or virus so it can no longer cause harm", _N, "neutralisation"),
        "neutralising": _e("neutralising", "a verb or adjective", "blocking a toxin or virus", _N, "neutralisation"),
    },
    "bio-antigen-presentation": {
        "antigen-presenting": _e("antigen-presenting", "an adjective", "displaying antigen so T cells can recognise it", _N, "antigen presentation"),
    },
    "bio-apoptosis": {
        "apoptotic": _e("apoptotic", "an adjective", "related to programmed cell death", _N, "apoptosis"),
    },
    "bio-adaptive": {
        "adapt": _e("adapt", "a verb", "to change in response to conditions", _A, "adaptive"),
        "adaptation": _e("adaptation", "a noun", "a change made in response to conditions", _A, "adaptive"),
    },
    "bio-anergy": {
        "anergic": _e("anergic", "an adjective", "alive but unable to respond to an antigen", _N, "anergy"),
    },
    "bio-monoclonal": {
        "clone": _e("clone", "a noun", "a group of cells from one original cell", _A, "monoclonal"),
    },
    "bio-chemotaxis": {
        "chemotactic": _e("chemotactic", "an adjective", "related to movement towards or away from a chemical", _N, "chemotaxis"),
    },
    "bio-attenuation": {
        "attenuate": _e("attenuate", "a verb", "to weaken a pathogen for use in a vaccine", _N, "attenuation"),
        "attenuated": _e("attenuated", "a verb or adjective", "weakened, as in a live vaccine", _N, "attenuation"),
    },
    "bio-transpiration": {
        "transpire": _e("transpire", "a verb", "to lose water vapour from a plant", _N, "transpiration"),
        "transpirational": _e("transpirational", "an adjective", "related to water-vapour loss from a plant", _N, "transpiration"),
    },
    "bio-meristem": {
        "meristematic": _e("meristematic", "an adjective", "able to divide and form new plant tissues", _N, "meristem"),
    },
    "bio-osmoregulation": {
        "osmoregulatory": _e("osmoregulatory", "an adjective", "related to control of water and solute balance", _N, "osmoregulation"),
    },
    "bio-stomata": {
        "stomatal": _e("stomatal", "an adjective", "related to the pores on a leaf", _N, "stomata"),
    },
    "bio-homeostasis": {
        "homeostatic": _e("homeostatic", "an adjective", "related to keeping a stable internal environment", _N, "homeostasis"),
    },
    "bio-photoperiod": {
        "photoperiodic": _e("photoperiodic", "an adjective", "responding to the length of the light period in a day", _N, "photoperiod"),
    },
    "bio-turgor": {
        "turgid": _e("turgid", "an adjective", "firm because the cell is full of water", _N, "turgor"),
    },
    "bio-lignification": {
        "lignified": _e("lignified", "a verb or adjective", "stiffened by deposited lignin", _N, "lignification"),
    },
    "bio-diploid": {
        "diploidy": _e("diploidy", "a noun", "the state of having two sets of chromosomes", _A, "diploid"),
    },
    "bio-morphology": {
        "morphological": _e("morphological", "an adjective", "related to form and structure", _N, "morphology"),
        "morphologically": _e("morphologically", "an adverb", "in terms of form and structure", _N, "morphology"),
    },
    "bio-mutualism": {
        "mutualistic": _e("mutualistic", "an adjective", "beneficial to both species", _N, "mutualism"),
    },
    "bio-translocation": {
        "translocate": _e("translocate", "a verb", "to move sugars and other solutes through the phloem", _N, "translocation"),
        "translocated": _e("translocated", "a verb or adjective", "moved through the phloem", _N, "translocation"),
    },
    "bio-cuticle": {
        "cuticular": _e("cuticular", "an adjective", "related to the waxy surface layer of a leaf or stem", _N, "cuticle"),
    },
    "bio-abscission": {
        "abscise": _e("abscise", "a verb", "to shed a leaf, flower, or fruit", _N, "abscission"),
    },
    # ----- food -----
    "food-denaturation": {
        "denature": _e("denature", "a verb", "to unfold a protein so it loses its usual shape", _N, "denaturation"),
        "denatured": _e("denatured", "a verb or adjective", "unfolded, no longer in the usual shape", _N, "denaturation"),
    },
    "food-bioavailability": {
        "bioavailable": _e("bioavailable", "an adjective", "able to be absorbed and used by the body", _N, "bioavailability"),
    },
    "food-gelatinisation": {
        "gelatinise": _e("gelatinise", "a verb", "to swell starch granules with heat and water", _N, "gelatinisation"),
        "gelatinised": _e("gelatinised", "a verb or adjective", "swollen by heat and water, as starch", _N, "gelatinisation"),
    },
    "food-emulsion": {
        "emulsify": _e("emulsify", "a verb", "to mix tiny droplets of one liquid through another", _N, "emulsion"),
    },
    "food-rancidity": {
        "rancid": _e("rancid", "an adjective", "having off-flavours or off-odours in fats or oils", _N, "rancidity"),
    },
    "food-antioxidant": {
        "antioxidative": _e("antioxidative", "an adjective", "able to slow oxidation", _N, "antioxidant"),
    },
    "food-hydrolysis": {
        "hydrolyse": _e("hydrolyse", "a verb", "to break a bond by reaction with water", _N, "hydrolysis"),
        "hydrolytic": _e("hydrolytic", "an adjective", "related to breaking a bond with water", _N, "hydrolysis"),
    },
    "food-caramelisation": {
        "caramelise": _e("caramelise", "a verb", "to brown sugars by heat", _N, "caramelisation"),
    },
    "food-retrogradation": {
        "retrograde": _e("retrograde", "a verb or adjective", "to realign, or realigned, as a starch gel ages", _N, "retrogradation"),
    },
    "food-peroxidation": {
        "peroxidise": _e("peroxidise", "a verb", "to form peroxides, especially in lipids", _N, "peroxidation"),
    },
    "food-hydrogenation": {
        "hydrogenate": _e("hydrogenate", "a verb", "to add hydrogen to unsaturated fats", _N, "hydrogenation"),
        "hydrogenated": _e("hydrogenated", "a verb or adjective", "with hydrogen added, as in some fats", _N, "hydrogenation"),
    },
    "food-polyphenol": {
        "polyphenolic": _e("polyphenolic", "an adjective", "related to plant compounds with several phenol groups", _N, "polyphenol"),
    },
    "food-glycaemic": {
        "glycaemia": _e("glycaemia", "a noun", "the level of sugar in the blood", _A, "glycaemic"),
    },
    "food-fortification": {
        "fortify": _e("fortify", "a verb", "to add nutrients to a food", _N, "fortification"),
        "fortified": _e("fortified", "a verb or adjective", "with extra nutrients added", _N, "fortification"),
    },
    "food-amphiphilic": {
        "amphiphile": _e("amphiphile", "a noun", "a molecule with both a water-loving and a water-hating part", _A, "amphiphilic"),
    },
    "food-volatile": {
        "volatility": _e("volatility", "a noun", "how readily something evaporates", _A, "volatile"),
        "volatilise": _e("volatilise", "a verb", "to turn into vapour", _A, "volatile"),
    },
    "food-unsaturated": {
        "unsaturation": _e("unsaturation", "a noun", "the presence of carbon-carbon double bonds", _A, "unsaturated"),
        "saturate": _e("saturate", "a verb", "to add enough hydrogen to remove double bonds", _A, "unsaturated"),
    },
    "food-coagulation": {
        "coagulate": _e("coagulate", "a verb", "to clump into a solid or semi-solid network", _N, "coagulation"),
        "coagulated": _e("coagulated", "a verb or adjective", "clumped into a solid or semi-solid", _N, "coagulation"),
    },
    "food-hydrophobic": {
        "hydrophobicity": _e("hydrophobicity", "a noun", "the tendency to avoid water", _A, "hydrophobic"),
        "hydrophobe": _e("hydrophobe", "a noun", "a substance or group that avoids water", _A, "hydrophobic"),
    },
    "food-crystallisation": {
        "crystallise": _e("crystallise", "a verb", "to form a regular crystal structure", _N, "crystallisation"),
        "crystalline": _e("crystalline", "an adjective", "having a regular crystal structure", _N, "crystallisation"),
    },
    "food-hygroscopic": {
        "hygroscopicity": _e("hygroscopicity", "a noun", "the ability to take up moisture from the air", _A, "hygroscopic"),
    },
    "food-amylose": {
        "amylose-rich": _e("amylose-rich", "an adjective", "containing a high amount of amylose", _N, "amylose"),
    },
    "food-digestibility": {
        "digestible": _e("digestible", "an adjective", "able to be broken down and absorbed", _N, "digestibility"),
        "digest": _e("digest", "a verb", "to break down food so it can be absorbed", _N, "digestibility"),
    },
    "food-chelation": {
        "chelate": _e("chelate", "a verb or noun", "to bind a metal ion at more than one point, or the bound form", _N, "chelation"),
        "chelating": _e("chelating", "a verb or adjective", "binding a metal ion like a claw", _N, "chelation"),
    },
    "food-viscosity": {
        "viscous": _e("viscous", "an adjective", "thick and resistant to flow", _N, "viscosity"),
        "viscoelastic": _e("viscoelastic", "an adjective", "both thick like a fluid and elastic like a solid", _N, "viscosity"),
    },
}
