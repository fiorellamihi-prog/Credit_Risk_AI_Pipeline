import pandas as pd
import requests
import os

# 1. PERCORSO FILE
percorso_file = 'Dati/loan_data_clean_ai.csv'

try:
    df = pd.read_csv(percorso_file)
    print("Dataset caricato con successo!")

    # 2. FUNZIONE DI ANALISI
    def chiedi_a_ollama(dati_cliente):
        url = "http://host.docker.internal:11434/api/generate"
        
        prompt = f"""
        Analizza il profilo di rischio credito basandoti esclusivamente sui dati forniti.
        Dati cliente: {dati_cliente.to_dict()}
        Stato della pratica: {dati_cliente['loan_status']}
        
        Procedi passo dopo passo:
        1. Analizza i dati finanziari chiave (reddito, durata del lavoro, debiti esistenti).
        2. Valuta il merito creditizio in relazione allo stato della pratica (Approvato/Rifiutato).
        3. Identifica la causa principale che ha determinato il risultato basandoti sui numeri.
        4. Infine, scrivi una breve spiegazione professionale in italiano per il cliente.
        Rispondi seguendo questo ragionamento logico.
        """
        
        payload = {
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
        
        try:
            risposta = requests.post(url, json=payload)
            return risposta.json().get("response", "Nessuna risposta ricevuta.")
        except Exception as e:
            return f"Errore connessione Ollama: {e}"

    # 3. TEST SUL PRIMO CLIENTE
    print("\n Interrogazione Llama 3 in corso...")
    primo_caso = df.iloc[0]
    risposta = chiedi_a_ollama(primo_caso)

    print("\n--- RISULTATO ---")
    print(f"STATO MUTUO: {primo_caso['loan_status']}")
    print(f"SPIEGAZIONE IA: {risposta}")

except Exception as e:
    print(f"❌ Errore generale: {e}")