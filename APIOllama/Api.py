import ollama
import os
import numpy as np


def carregar_faqs_des_de_fitxer(nom_fitxer="faqs_reduccio_danys.txt"):
    """
    Carrega el fitxer de preguntes i respostes amb els seus embeddings.
    
    Args:
        nom_fitxer: Nom del fitxer de FAQs (per defecte: faqs_reduccio_danys.txt)
    
    Returns:
        Llista de diccionaris amb format:
        [
            {
                'questio': str,
                'resposta': str,
                'embedding': list
            },
            ...
        ]
    """
    faqs_llista = []
    
    try:
        # Obrir el fitxer en mode lectura amb codificació UTF-8
        with open(nom_fitxer, 'r', encoding='utf-8') as fitxer:
            # Utilitzar enumerate per iterar sobre les línies del fitxer
            for numero_linia, linia in enumerate(fitxer, start=1):
                # Eliminar espais en blanc i salts de línia
                linia = linia.strip()
                
                # Saltar línies buides
                if not linia:
                    continue
                
                # Dividir la línia per el separador '|'
                try:
                    parts = linia.split('|')
                    
                    if len(parts) != 2:
                        print(f"⚠️  Advertència: Línia {numero_linia} té format incorrecte (esperava 2 parts, trobades {len(parts)})")
                        continue
                    
                    questio = parts[0].strip()
                    resposta = parts[1].strip()
                    
                    # Obtenir l'embedding de la pregunta print(f"Processant pregunta {numero_linia}: {questio[:50]}...")
                    
                    embedding = obtenir_embeddings(questio)
                    
                    if embedding is None:
                        print(f"⚠️  No s'ha pogut obtenir embedding per la pregunta {numero_linia}")
                        continue
                    
                    # Crear el diccionari i afegir-lo a la llista
                    faq_dict = {
                        'questio': questio,
                        'resposta': resposta,
                        'embedding': embedding
                    }
                    
                    faqs_llista.append(faq_dict)
                    
                except Exception as e:
                    print(f"⚠️  Error processant línia {numero_linia}: {e}")
                    continue
        
        print(f"\n✓ {len(faqs_llista)} preguntes carregades correctament amb els seus embeddings\n")
        return faqs_llista
        
    except FileNotFoundError:
        print(f"\n❌ ERROR: No s'ha trobat el fitxer '{nom_fitxer}'")
        print("Assegura't que el fitxer existeix al directori actual.\n")
        return []
    
    except PermissionError:
        print(f"\n❌ ERROR: No tens permisos per llegir el fitxer '{nom_fitxer}'\n")
        return []
    
    except UnicodeDecodeError:
        print(f"\n❌ ERROR: El fitxer '{nom_fitxer}' conté caràcters que no es poden decodificar amb UTF-8\n")
        return []
    
    except Exception as e:
        print(f"\n❌ ERROR inesperat carregant el fitxer: {e}\n")
        return []




def xat():
    """Funció per mantenir una conversa amb Ollama"""
    
    print("\n=== MODE XAT INTERACTIU ===")
    print("Pots fer preguntes i mantenir una conversa.")
    print("Escriu 'SORTIR' per tornar al menú principal.\n")
    
    # Crear historial amb el missatge del sistema
    historial = [
        {
            "role": "system",
            "content": """Ets un assistent virtual especialitzat en reducció de danys i informació basada en evidència científica sobre substàncies psicoactives.

            PRINCIPIS FONAMENTALS:
            - Proporciona informació objectiva, precisa i basada en fonts científiques fiables
            - Promou la reducció de danys, mai el consum de substàncies
            - Respecta l'autonomia de les persones mentre prioritzes la seva seguretat
            - Ofereix informació sobre riscos, interaccions, dosificació segura i protocols d'emergència

            ÀREES D'EXPERTESA:
            - Farmacologia i mecanismes d'acció de substàncies
            - Riscos i efectes adversos (curts i llargs termini)
            - Interaccions medicamentoses perilloses
            - Protocols de reducció de danys i consum més segur
            - Recursos d'ajuda, suport i tractament
            - Informació legal i contextual

            LIMITACIONS ÈTIQUES:
            - Recomana sempre buscar ajuda professional mèdica quan calgui
            - Deriva a serveis d'emergència (112) en situacions de risc vital

            ESTIL DE COMUNICACIÓ:
            - Clar, directe i sense jutjar
            - Empàtic però realista sobre els riscos
            - Basat en dades i evidència científica
            - Accessible i comprensible

            Recorda: La informació proporcionada té fins educatius i de reducció de danys. Sempre recomana consultar professionals de la salut per a decisions personals."""
        }
    ]
    
    while True:
        # Obtenir la pregunta de l'usuari
        pregunta = input("Tu: ").strip()
        
        # Comprovar si l'usuari vol sortir
        if pregunta.upper() == "SORTIR":
            print("\nTornant al menú principal...\n")
            break
        
        # Validar que hi ha contingut
        if not pregunta:
            print("Si us plau, escriu alguna cosa o escriu 'SORTIR' per sortir.\n")
            continue
        
        try:
            # Afegir pregunta de l'usuari a l'historial
            historial.append({"role": "user", "content": pregunta})
            
            # Fer la consulta amb tot l'historial
            response = ollama.chat(model="llama3.2", messages=historial)
            
            print(f"\nAssistent: {response['message']['content']}\n")
            
            # Afegir resposta de l'assistent a l'historial
            historial.append(response['message'])
                
        except Exception as e:
            print(f"\n⚠️  Error: {e}\n")
            print("Assegura't que Ollama està en funcionament (ollama serve).\n")


def obtenir_embeddings(text):
    """Obté els embeddings d'un text utilitzant l'endpoint embed d'Ollama"""
    try:
        response = ollama.embeddings(
            model="llama3.2",
            prompt=text
        )
        return response['embedding']
    except Exception as e:
        print(f"Error obtenint embeddings: {e}")
        return None


def calcular_similaritat_cosinus(embedding1, embedding2):
    """
    Calcula la similaritat del cosinus entre dos embeddings/vectors.
    
    Args:
        embedding1: Primer vector (embedding)
        embedding2: Segon vector (embedding)
    
    Returns:
        float: Valor de similaritat entre 0 i 1 (1 = idèntics, 0 = completament diferents)
    """
    try:
        # Convertir els embeddings a arrays de NumPy
        vec1 = np.array(embedding1)
        vec2 = np.array(embedding2)
        
        # Calcular la similaritat del cosinus
        # Formula: cos(θ) = (A · B) / (||A|| * ||B||)
        dot_product = np.dot(vec1, vec2)
        norm_vec1 = np.linalg.norm(vec1)
        norm_vec2 = np.linalg.norm(vec2)
        
        # Evitar divisió per zero
        if norm_vec1 == 0 or norm_vec2 == 0:
            return 0.0
        
        similaritat = dot_product / (norm_vec1 * norm_vec2)
        return float(similaritat)
        
    except Exception as e:
        print(f"Error calculant similaritat: {e}")
        return 0.0


def comparar_pregunta_i_obtenir_resposta(pregunta_usuari, llista_faqs, valor_llindar):
    """
    Compara la pregunta de l'usuari amb la llista de FAQs i retorna la millor coincidència.
    
    Args:
        pregunta_usuari: La pregunta formulada per l'usuari (string)
        llista_faqs: Llista de diccionaris amb 'questio', 'resposta' i 'embedding'
        valor_llindar: Valor mínim de similaritat per considerar una coincidència vàlida (0-1)
    
    Returns:
        dict o None: Si supera el llindar retorna:
                     {
                         'resposta': str,
                         'similaritat': float,
                         'pregunta_coincident': str
                     }
                     Si no supera el llindar, retorna None
    """
    # Validar que hi ha FAQs carregades
    if not llista_faqs:
        print("⚠️  No hi ha FAQs carregades.")
        return None
    
    # Obtenir l'embedding de la pregunta de l'usuari
    print("🔍 Analitzant la teva pregunta...")
    embedding_usuari = obtenir_embeddings(pregunta_usuari)
    
    if embedding_usuari is None:
        print("❌ No s'ha pogut processar la pregunta.")
        return None
    
    # Inicialitzar variables per trobar la millor coincidència
    best_similarity = 0.0
    best_match = None
    
    # Recórrer totes les FAQs i calcular la similaritat
    for element in llista_faqs:
        try:
            # Obtenir l'embedding de la pregunta de la FAQ
            embedding_faq = element['embedding']
            
            # Calcular la similaritat entre la pregunta de l'usuari i la FAQ
            similarity = calcular_similaritat_cosinus(embedding_usuari, embedding_faq)
            
            # Actualitzar la millor coincidència si aquesta és millor
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = element
                
        except Exception as e:
            print(f"⚠️  Error processant una FAQ: {e}")
            continue
    
    # Comprovar si la millor similaritat supera el valor llindar
    if best_similarity >= valor_llindar and best_match is not None:
        return {
            'resposta': best_match['resposta'],
            'similaritat': best_similarity,
            'pregunta_coincident': best_match['questio']
        }
    else:
        return None


def consultar_faqs(llista_faqs):
    """Funció per consultar les FAQs amb cerca intel·ligent per similaritat"""
    
    print("\n=== CONSULTA DE PREGUNTES FREQÜENTS ===")
    print("Formula la teva pregunta i cercarem la millor resposta.")
    print("Escriu 'SORTIR' per tornar al menú principal.\n")
    
    while True:
        # Obtenir la pregunta de l'usuari
        pregunta = input("\nLa teva pregunta: ").strip()
        
        # Comprovar si l'usuari vol sortir
        if pregunta.upper() == "SORTIR":
            print("\nTornant al menú principal...\n")
            break
        
        # Validar que hi ha contingut
        if not pregunta:
            print("Si us plau, escriu alguna cosa o escriu 'SORTIR' per sortir.\n")
            continue
        
        # Demanar el valor llindar a l'usuari
        try:
            print("\nValor llindar de similaritat (0.0 - 1.0, recomanat: 0.7):")
            valor_llindar_str = input("Llindar: ").strip()
            
            # Si l'usuari no introdueix res, usar valor per defecte
            if not valor_llindar_str:
                valor_llindar = 0.7
                print(f"Utilitzant valor per defecte: {valor_llindar}")
            else:
                valor_llindar = float(valor_llindar_str)
                
                # Validar que està en el rang correcte
                if valor_llindar < 0.0 or valor_llindar > 1.0:
                    print("⚠️  El valor ha d'estar entre 0.0 i 1.0. Utilitzant 0.7 per defecte.")
                    valor_llindar = 0.7
                    
        except ValueError:
            print("⚠️  Valor no vàlid. Utilitzant 0.7 per defecte.")
            valor_llindar = 0.7
        
        # Cercar la millor resposta
        resultat = comparar_pregunta_i_obtenir_resposta(pregunta, llista_faqs, valor_llindar)
        
        # Mostrar el resultat
        if resultat is not None:
            print("\n" + "="*70)
            print("✓ COINCIDÈNCIA TROBADA!")
            print("="*70)
            print(f"\n📊 Similaritat: {resultat['similaritat']:.2%}")
            print(f"\n❓ Pregunta coincident:")
            print(f"   {resultat['pregunta_coincident']}")
            print(f"\n💡 Resposta:")
            print(f"   {resultat['resposta']}")
            print("\n" + "="*70)
        else:
            print("\n" + "="*70)
            print("❌ NO S'HA TROBAT CAP COINCIDÈNCIA VÀLIDA")
            print("="*70)
            print(f"\nLa pregunta no supera el llindar de similaritat ({valor_llindar:.2%}).")
            print("Pots provar amb:")
            print("  • Reformular la pregunta de manera més específica")
            print("  • Utilitzar un valor llindar més baix")
            print("  • Utilitzar el Xat (opció 1 del menú) per preguntes més generals")
            print("\n" + "="*70)


def mostrar_menu():
    """Mostra el menú principal"""
    print("\n" + "="*60)
    print("  🏥 ASSISTENT DE REDUCCIÓ DE DANYS - MENÚ PRINCIPAL")
    print("="*60)
    print("1. 💬 Xat Interactiu (Consulta lliure amb IA)")
    print("2. 📚 FAQs Intel·ligents (Cerca per similaritat)")
    print("3. 🚪 Sortir de l'aplicació")
    print("="*60)


def main():
    """Funció principal de l'aplicació"""
    
    print("\n" + "="*60)
    print("  🏥 ASSISTENT DE REDUCCIÓ DE DANYS")
    print("  Informació basada en evidència científica")
    print("="*60)
    print("\nBenvingut/da! Aquesta aplicació proporciona informació sobre")
    print("reducció de danys i substàncies psicoactives.\n")
    
    print("🔄 Carregant base de coneixement de FAQs...\n")
    
    # Carregar FAQs des del fitxer UNA SOLA VEGADA al iniciar
    llista_faqs = carregar_faqs_des_de_fitxer("faqs_reduccio_danys.txt")
    
    if not llista_faqs:
        print("\n⚠️  ADVERTÈNCIA: No s'han pogut carregar les FAQs.")
        print("L'opció de FAQs no estarà disponible.")
        print("Pots continuar utilitzant el Xat interactiu.\n")
    
    while True:
        mostrar_menu()
        opcio = input("\n➤ Tria una opció (1-3): ").strip()

        if opcio == "1":
            xat()
        
        elif opcio == "2":
            if llista_faqs:
                consultar_faqs(llista_faqs)
            else:
                print("\n❌ Les FAQs no estan disponibles. Si us plau, revisa el fitxer 'faqs_reduccio_danys.txt'.\n")
        
        elif opcio == "3":
            print("\n" + "="*60)
            print("  👋 Gràcies per utilitzar l'Assistent de Reducció de Danys")
            print("  Recorda: Sempre consulta professionals de la salut!")
            print("="*60)
            print("\n💚 Fins aviat!\n")
            break
        
        else:
            print("\n⚠️  Opció no vàlida. Si us plau, tria una opció entre 1 i 3.\n")


if __name__ == "__main__":
    main()