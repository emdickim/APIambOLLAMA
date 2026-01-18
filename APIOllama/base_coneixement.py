"""
Base de Coneixement per a Reducció de Danys
Sistema d'informació sobre substàncies psicoactives basat en evidència científica
"""

# ============================================================================
# INFORMACIÓ GENERAL SOBRE REDUCCIÓ DE DANYS
# ============================================================================

PRINCIPIS_REDUCCIO_DANYS = {
    "definicio": """La reducció de danys és un conjunt d'estratègies que busquen minimitzar 
    els efectes negatius associats al consum de substàncies, sense necessàriament requerir 
    l'abstenció completa.""",
    
    "principis_clau": [
        "Respecte i dignitat per a totes les persones",
        "Informació objectiva basada en evidència",
        "Pragmatisme: reconeixement de la realitat del consum",
        "Enfocament en la minimització de riscos",
        "Autonomia personal i decisió informada",
        "Sense judici ni estigmatització"
    ]
}

# ============================================================================
# PROTOCOLS DE SEGURETAT GENERALS
# ============================================================================

PROTOCOLS_SEGURETAT = {
    "abans_del_consum": [
        "🔍 Informar-se sobre la substància, efectes i riscos",
        "⚖️ Utilitzar balances de precisió per dosificar amb exactitud",
        "🧪 Test de substàncies (kits de reagents) si és possible",
        "👥 Mai consumir sol/a: presència d'una persona sobria",
        "📍 Entorn segur i confortable",
        "⏰ Planificar temps suficient sense responsabilitats",
        "🚫 Evitar mescles de substàncies",
        "💊 Revisar interaccions amb medicació habitual",
        "🍽️ Estat físic adequat (descansat, hidratat, nutrició)"
    ],
    
    "durant_el_consum": [
        "💧 Mantenir hidratació adequada (aigua, no excessiva)",
        "🌡️ Control de temperatura corporal i ventilació",
        "⏱️ Respetar intervals entre dosis (wait and see)",
        "📉 Començar amb dosis baixes (threshold dose)",
        "🧘 Mantenir calma si apareixen efectes inesperats",
        "📱 Telèfon accessible per a emergències"
    ],
    
    "despres_del_consum": [
        "🛌 Descansar adequadament",
        "🥗 Recuperar nutrients i hidratació",
        "🧠 Temps d'integració i reflexió",
        "📊 Documentar l'experiència (efectes, dosis, duració)",
        "⏳ Respectar períodes de temps entre consums",
        "💬 Buscar suport si apareixen problemes"
    ]
}

# ============================================================================
# SENYES D'ALARMA I EMERGÈNCIES
# ============================================================================

SENYALS_EMERGENCIA = {
    "cridar_112_immediatament": [
        "❗ Pèrdua de consciència o dificultat per despertar",
        "🫁 Respiració irregular, molt lenta o aturada",
        "💙 Llavis o pell blavosa (cianosi)",
        "🤮 Vòmits incontrolables amb pèrdua de consciència",
        "💓 Dolor intens al pit o palpitacions severes",
        "🧠 Convulsions o espasmes",
        "🌡️ Temperatura corporal extremadament alta (>40°C) o baixa",
        "🩸 Hemorràgies o lesions greus",
        "😰 Ansietat extrema, pànic incontrolable o psicosi",
        "🤯 Pensaments suïcides o conducta autolesiva"
    ],
    
    "que_fer_emergencia": [
        "1️⃣ CRIDAR 112 immediatament - proporcionar ubicació exacta",
        "2️⃣ Mantenir la persona conscient i despertada si és possible",
        "3️⃣ Posició de seguretat lateral (recuperació) si està inconscient",
        "4️⃣ NO deixar la persona sola mai",
        "5️⃣ Proporcionar informació honesta als serveis d'emergència",
        "6️⃣ NO induir el vòmit tret que ho indiqui personal mèdic",
        "7️⃣ Preparar mostra de la substància consumida (si disponible)"
    ],
    
    "posicio_seguretat": """
    🔄 POSICIÓ LATERAL DE SEGURETAT (PLS):
    - Col·locar la persona de costat
    - Cap lleugerament inclinat cap enrere
    - Boca cap avall per evitar ofegament
    - Braç superior doblegat per estabilitat
    - Cama superior doblegada 90°
    - Vigilar respiració constantment
    """
}

# ============================================================================
# INTERACCIONS PERILLOSES COMUNES
# ============================================================================

INTERACCIONS_CRITIQUES = {
    "depressors_sistema_nerviós": {
        "substancies": ["Alcohol", "Benzodiazepines", "Opioides", "GHB/GBL"],
        "risc": "🚨 MÀ DEPRESSIÓ RESPIRATÒRIA - Potencialment FATAL",
        "mecanisme": "Efecte additiu/sinèrgic sobre depressió del SNC",
        "exemple": "Alcohol + Benzodiazepines = Risc molt elevat d'overdosi"
    },
    
    "estimulants_cardiotoxicitat": {
        "substancies": ["Cocaïna", "Amfetamines", "MDMA", "Cafeïna alta dosi"],
        "risc": "⚠️ Sobrecàrrega cardiovascular, arítmies, infart",
        "mecanisme": "Efecte acumulatiu sobre sistema cardiovascular",
        "exemple": "Cocaïna + Alcohol = Cocaetilè (més tòxic)"
    },
    
    "serotoninergics": {
        "substancies": ["MDMA", "SSRI", "IMAO", "Tramadol", "LSD", "Ayahuasca"],
        "risc": "🚨 SÍNDROME SEROTONINÈRGICA - Potencialment FATAL",
        "mecanisme": "Excés de serotonina al sistema nerviós",
        "símptomes": "Confusió, agitació, sudoració, tremolors, temperatura alta"
    },
    
    "imao": {
        "substancies": ["Ayahuasca", "Peganum harmala", "alguns antidepressius"],
        "risc": "⚠️ Interaccions amb tiramina i altres substàncies",
        "dieta": "Requereix dieta especial sense tiramina (formatges, carns curades)",
        "medicacio": "Incompatible amb molts fàrmacs i drogues"
    }
}

# ============================================================================
# RECURSOS D'AJUDA I SUPORT
# ============================================================================

RECURSOS_CATALUNYA = {
    "emergencies": {
        "112": "Emergències mèdiques i urgències vitals",
        "061": "CatSalut Respon - Atenció sanitària urgent"
    },
    
    "atencio_droges": {
        "CAS": {
            "nom": "Centres d'Atenció i Seguiment (CAS)",
            "descripcio": "Atenció especialitzada en addiccions",
            "servei": "Gratuït i confidencial",
            "telefon": "Consultar CAS més proper al CAP"
        },
        
        "energia": {
            "nom": "Associació Benestar i Desenvolupament (ABD)",
            "web": "abd-ong.org/energia",
            "descripcio": "Reducció de danys en espais d'oci nocturn",
            "servei": "Anàlisi de substàncies, informació, suport"
        },
        
        "drug_checking": {
            "nom": "Energy Control",
            "web": "energycontrol.org",
            "servei": "Anàlisi de substàncies online i presencial",
            "descripcio": "Informació sobre composició real de substàncies"
        }
    },
    
    "suport_online": {
        "chat_AIDE": {
            "nom": "Chat AIDE",
            "web": "proyectoaide.org",
            "horari": "Disponible diversos idiomes",
            "descripcio": "Assessorament sobre drogues i addiccions"
        },
        
        "psychonautwiki": {
            "web": "psychonautwiki.org",
            "idioma": "Anglès",
            "descripcio": "Base de dades exhaustiva sobre substàncies"
        },
        
        "tripsit": {
            "web": "tripsit.me",
            "servei": "Suport en temps real durant bad trips (anglès)"
        }
    },
    
    "prevenció": {
        "salut_jove": {
            "telefon": "900 702 702",
            "descripcio": "Informació i orientació per a joves (anònim)"
        }
    }
}

# ============================================================================
# TEST DE SUBSTÀNCIES (DRUG CHECKING)
# ============================================================================

DRUG_TESTING = {
    "importancia": """Els test de substàncies són fonamentals per la reducció de danys.
    Permeten identificar adulterants perillosos i verificar la identitat de la substància.""",
    
    "tipus_tests": {
        "kits_reagents": {
            "descripcio": "Test colorimètrics ràpids (Marquis, Mecke, Mandelin, etc.)",
            "pros": "Ràpids, econòmics, portàtils",
            "contras": "No quantitatiu, no detecta tot",
            "on": "Energy Control, Amazon, smartshops"
        },
        
        "fentanyl_strips": {
            "descripcio": "Tires reactives per detectar fentanil",
            "importancia": "CRÍTIC per opioides i cocaïna",
            "disponibilitat": "Online, algunes farmàcies"
        },
        
        "laboratori": {
            "descripcio": "Anàlisi complet (GC-MS, HPLC)",
            "pros": "Resultats precisos, quantitatius",
            "on": "Energy Control (servei per correu)",
            "temps": "2-4 setmanes"
        }
    },
    
    "adulterants_comuns": {
        "mdma": ["Metilona", "Eutilona", "N-etilpentilona", "Cafeïna", "PMA/PMMA"],
        "lsd": ["NBOMe (molt perillós)", "DOx"],
        "cocaina": ["Levamisol", "Fenacetina", "Lidocaïna", "Fentanil"],
        "heroina": ["Fentanil i anàlegs (EXTRAMORTALS)"],
        "ketamina": ["PCP anàlegs", "MXE"]
    }
}

# ============================================================================
# INFORMACIÓ PER CATEGORIES DE SUBSTÀNCIES
# ============================================================================

CATEGORIES_SUBSTANCIES = {
    "depressors": {
        "exemples": ["Alcohol", "Benzodiazepines", "GHB/GBL", "Opioides"],
        "efectes": "Reducció activitat SNC, relaxació, sedació",
        "riscos_principals": [
            "Depressió respiratòria",
            "Pèrdua de consciència",
            "Addicció física severa",
            "Síndrome d'abstinència perillosa (alcohol, benzos)"
        ],
        "reduccio_danys": [
            "MAI mesclar depressors entre ells",
            "Dosis molt baixes si es combinen",
            "Control respiratori constant",
            "Posició de seguretat si hi ha sedació"
        ]
    },
    
    "estimulants": {
        "exemples": ["Cocaïna", "Amfetamines", "MDMA", "Metilfenidat"],
        "efectes": "Augment activitat SNC, eufòria, energia",
        "riscos_principals": [
            "Sobrecàrrega cardiovascular",
            "Hipertèrmia (MDMA)",
            "Neurotoxicitat (amb ús crònic)",
            "Psicosi estimulant",
            "Addicció psicològica"
        ],
        "reduccio_danys": [
            "Hidratació adequada (no excessiva amb MDMA)",
            "Descansos i refredament (entorns calurosos)",
            "Evitar redosificar compulsivament",
            "Suplements (MDMA: antioxidants, Mg)",
            "Períodes de descans entre consums (MDMA: 3 mesos mínim)"
        ]
    },
    
    "psiquedelics": {
        "exemples": ["LSD", "Psilocibina", "DMT", "Mescalina", "2C-x"],
        "efectes": "Alteració percepció, consciència, pensament",
        "riscos_principals": [
            "Bad trip (ansietat, pànic)",
            "HPPD (flashbacks persistents)",
            "Desencadenament problemes psicològics latents",
            "Accidents per judici alterat"
        ],
        "reduccio_danys": [
            "Set & Setting (estat mental i entorn segur)",
            "Trip sitter (persona sobria de confiança)",
            "Començar amb dosis baixes",
            "Evitar si hi ha historial psiquiàtric familiar",
            "No conduir ni activitats perilloses",
            "Integració post-experiència"
        ]
    },
    
    "dissociatius": {
        "exemples": ["Ketamina", "PCP", "DXM", "MXE"],
        "efectes": "Desconnexió cos-ment, anestèsia, alteració realitat",
        "riscos_principals": [
            "K-hole (immobilització completa)",
            "Lesions per pèrdua coordinació",
            "Problemes vesicals (ketamina crònica)",
            "Confusió i deliris"
        ],
        "reduccio_danys": [
            "Estar assegut o estirat",
            "Entorn segur sense obstacles",
            "Mai conducir o fer activitats físiques",
            "Limitar freqüència d'ús",
            "Via d'administració més segura (no injectat)"
        ]
    }
}

# ============================================================================
# CONSELLS ESPECÍFICS PER VIES D'ADMINISTRACIÓ
# ============================================================================

VIES_ADMINISTRACIO = {
    "oral": {
        "avantatges": "Més segura, efectes graduats, duració llarga",
        "desavantatges": "Inici lent (30-90 min), difícil dosificar amb precisió",
        "consells": [
            "Estómac no completament ple",
            "Esperar temps adequat abans de redosificar",
            "Més fàcil controlar la dosis"
        ]
    },
    
    "intranasal": {
        "avantatges": "Inici ràpid (5-15 min), efecte més curt",
        "desavantatges": "Danys nasals, addicció més ràpida",
        "reduccio_danys": [
            "Triturar molt fi per evitar talls",
            "Alternar forats nasals",
            "Aclarir amb aigua després",
            "Tub propi (no compartir - VIH, Hepatitis C)",
            "Crema hidratant nasal després"
        ]
    },
    
    "fumada_vaporitzada": {
        "avantatges": "Inici molt ràpid, control dosis",
        "desavantatges": "Danys pulmonars, addicció ràpida",
        "reduccio_danys": [
            "Vaporitzar és millor que fumar",
            "Equip propi (no compartir)",
            "Respiracions profundes després"
        ]
    },
    
    "injectada": {
        "risc": "🚨 MÉS PERILLOSA - Evitar sempre que sigui possible",
        "riscos": [
            "VIH, Hepatitis B/C",
            "Infeccions bacterianes",
            "Abscesos, endocarditis",
            "Overdosi instantània",
            "Danys venosos"
        ],
        "reduccio_danys_extrema": [
            "Material estèril NOU cada vegada",
            "Mai compartir agulles/xeringues",
            "Desinfectar zona d'injecció",
            "Rotar punts d'injecció",
            "Tenir naloxona disponible (opioides)",
            "Test de dosi (fer bump test)",
            "Accés a programes de bescanvi d'agulles"
        ]
    }
}

# ============================================================================
# NALOXONA - ANTÍDOT D'OPIOIDES
# ============================================================================

NALOXONA_INFO = {
    "que_es": """La naloxona (Narcan) és un antídot que reverteix ràpidament 
    l'overdosi d'opioides. És segura, no addictiva i pot salvar vides.""",
    
    "quan_usar": [
        "Persona inconscient amb sospita d'opioides",
        "Respiració molt lenta o aturada",
        "Llavis blaus",
        "No respon a estímuls"
    ],
    
    "com_usar": {
        "nasal": [
            "1. Cridar 112 PRIMER",
            "2. Col·locar persona en posició de seguretat",
            "3. Administrar spray nasal (1 dosi per forat)",
            "4. Si no millora en 2-3 min, repetir dosi",
            "5. Mantenir vigilància - pot requerir dosis múltiples"
        ],
        "intramuscular": [
            "Injectar al muscle (cuixa o braç)",
            "Mateixos passos que via nasal"
        ]
    },
    
    "important": [
        "La naloxona només funciona amb opioides",
        "L'efecte dura 30-90 min (menys que molts opioides)",
        "Cal vigilància mèdica contínua",
        "Pot causar síndrome d'abstinència sobtat",
        "Disponible sense recepta a moltes farmàcies"
    ],
    
    "on_conseguir": [
        "Farmàcies (sense recepta en molts llocs)",
        "Programes de reducció de danys",
        "Centres d'atenció a drogodependències",
        "Kits gratuïts en alguns programes"
    ]
}

# ============================================================================
# MYTHS VS REALITAT
# ============================================================================

MYTHS_REALITAT = {
    "myth_1": {
        "myth": "Les drogues naturals són segures",
        "realitat": "L'origen natural no garanteix seguretat. Exemples: tabac, alcohol, escopolamina (burundanga), cicuta, amanita phalloides són naturals i potencialment mortals."
    },
    
    "myth_2": {
        "myth": "L'èxtasi fa forats al cervell",
        "realitat": "No causa forats físics. Pot causar neurotoxicitat amb ús crònic i dosis altes, afectant neurones serotoninèrgiques."
    },
    
    "myth_3": {
        "myth": "El cànnabis no crea addicció",
        "realitat": "Pot crear dependència psicològica (~9% usuaris, més en inici precoç). La síndrome d'abstinència existeix però és menys severa que altres substàncies."
    },
    
    "myth_4": {
        "myth": "Beure aigua en èxtasi és perillós",
        "realitat": "La hidratació adequada és important. El perill és la HIPERhidratació (intoxicació per aigua). Recomanació: 250-500ml/hora en ambient calurós."
    },
    
    "myth_5": {
        "myth": "L'LSD et pot deixar 'cuinat' per sempre",
        "realitat": "Poc probable amb ús ocasional. Pot desencadenar problemes psiquiàtrics latents en persones predisposades. HPPD és real però rar."
    },
    
    "myth_6": {
        "myth": "Si prens el mateix que un amic, tindreu els mateixos efectes",
        "realitat": "Factors individuals (pes, metabolisme, tolerància, genètica, medicació, estat mental) causen grans variacions en efectes."
    }
}

# ============================================================================
# GLOSSARI DE TERMES
# ============================================================================

GLOSSARI = {
    "threshold_dose": "Dosi mínima perceptible d'una substància",
    "common_dose": "Dosi típica que produeix efectes esperats",
    "strong_dose": "Dosi alta amb efectes intensos",
    "set_and_setting": "Estat mental i entorn físic/social durant l'experiència",
    "trip_sitter": "Persona sobria que acompanya i cuida durant una experiència",
    "comedown": "Període de baixada dels efectes amb possible malestar",
    "comeup": "Període inicial quan comencen els efectes",
    "tolerance": "Reducció d'efectes amb ús repetit, requereix dosis més altes",
    "cross_tolerance": "Tolerància compartida entre substàncies similars",
    "withdrawal": "Síndrome d'abstinència quan es deixa de consumir",
    "redosing": "Prendre dosis addicionals durant mateixa sessió",
    "k-hole": "Estat dissociatiu profund amb ketamina",
    "bad_trip": "Experiència psiquedèlica negativa amb ansietat/pànic",
    "ego_death": "Dissolució temporal del sentit de jo/identitat",
    "bioavailability": "Percentatge de substància que arriba al torrent sanguini"
}

# ============================================================================
# FUNCIÓ HELPER PER ACCEDIR A LA INFORMACIÓ
# ============================================================================

def obtenir_info(categoria, subcategoria=None):
    """
    Funció helper per accedir fàcilment a la informació de la base de coneixement
    
    Exemples:
    - obtenir_info("protocols_seguretat")
    - obtenir_info("recursos_catalunya", "emergencies")
    - obtenir_info("myths_realitat")
    """
    categories_disponibles = {
        "principis": PRINCIPIS_REDUCCIO_DANYS,
        "protocols": PROTOCOLS_SEGURETAT,
        "emergencies": SENYALS_EMERGENCIA,
        "interaccions": INTERACCIONS_CRITIQUES,
        "recursos": RECURSOS_CATALUNYA,
        "testing": DRUG_TESTING,
        "categories": CATEGORIES_SUBSTANCIES,
        "vies": VIES_ADMINISTRACIO,
        "naloxona": NALOXONA_INFO,
        "myths": MYTHS_REALITAT,
        "glossari": GLOSSARI
    }
    
    if categoria not in categories_disponibles:
        return f"Categoria '{categoria}' no trobada. Disponibles: {', '.join(categories_disponibles.keys())}"
    
    info = categories_disponibles[categoria]
    
    if subcategoria:
        if isinstance(info, dict) and subcategoria in info:
            return info[subcategoria]
        else:
            return f"Subcategoria '{subcategoria}' no trobada en '{categoria}'"
    
    return info


if __name__ == "__main__":
    print("=" * 70)
    print("BASE DE CONEIXEMENT - REDUCCIÓ DE DANYS")
    print("=" * 70)
    print("\nAquest fitxer conté informació estructurada sobre reducció de danys.")
    print("Utilitzar: from base_coneixement import *")
    print("\nCategories disponibles:")
    print("  - PRINCIPIS_REDUCCIO_DANYS")
    print("  - PROTOCOLS_SEGURETAT")
    print("  - SENYALS_EMERGENCIA")
    print("  - INTERACCIONS_CRITIQUES")
    print("  - RECURSOS_CATALUNYA")
    print("  - DRUG_TESTING")
    print("  - CATEGORIES_SUBSTANCIES")
    print("  - VIES_ADMINISTRACIO")
    print("  - NALOXONA_INFO")
    print("  - MYTHS_REALITAT")
    print("  - GLOSSARI")
    print("\nFunció helper: obtenir_info('categoria', 'subcategoria')")
    print("=" * 70)
