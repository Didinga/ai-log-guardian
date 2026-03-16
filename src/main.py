import os
import sys
# Přidáme aktuální složku do cesty, aby Python viděl složku 'src'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.parser import LogParser
from src.model import AnomalyDetector
from src.visualizer import LogVisualizer # <--- NOVÉ

def run_guardian():
    log_file = "data/access.log"
    
    if not os.path.exists(log_file):
        print(f"❌ Chyba: Soubor {log_file} neexistuje!")
        return

    # --- 1. KROK: PARSOVÁNÍ ---
    print("⏳ Načítám a parsuji data...")
    parser = LogParser(log_file)
    features, original_df = parser.parse()
    print("✅ Data připravena.")

    # --- 2. KROK: AI DETEKCE ---
    print("🤖 Trénuji AI model a hledám anomálie...")
    detector = AnomalyDetector(contamination=0.05)
    detector.train(features)
    
    # Přidáme predikce zpět do původního DataFrame
    original_df['is_anomaly'] = detector.detect(features)
    
    # --- 3. KROK: VÝSLEDKY A VIZUALIZACE ---
    anomalies = original_df[original_df['is_anomaly'] == -1]
    print(f"⚠️ Detekováno {len(anomalies)} anomálií.")
    
    if not anomalies.empty:
        print("\nVzorek útoků (IP a URL):")
        print(anomalies[['ip', 'url']].head(10))

    # --- 4. KROK: GRAF --- <--- NOVÉ
    print("\n📊 Generuji graf...")
    visualizer = LogVisualizer(original_df)
    visualizer.plot_anomalies("anomalies_plot.png")
    print("✨ Hotovo!")

if __name__ == "__main__":
    run_guardian()
