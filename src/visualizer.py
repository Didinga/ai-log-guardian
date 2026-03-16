import matplotlib.pyplot as plt
import pandas as pd

class LogVisualizer:
    def __init__(self, df):
        self.df = df

    def plot_anomalies(self, output_filename="anomalies_plot.png"):
        """Vytvoří graf, kde anomálie svítí červeně."""
        
        # Rozdělíme data na normální a anomálie
        normal = self.df[self.df['is_anomaly'] == 1]
        anomalies = self.df[self.df['is_anomaly'] == -1]

        plt.figure(figsize=(12, 6))

        # 1. Vykreslíme normální provoz (zelené tečky)
        plt.scatter(normal.index, normal['url_len'], 
                    color='green', label='Normální', alpha=0.5, s=10)

        # 2. Vykreslíme anomálie (červené křížky)
        plt.scatter(anomalies.index, anomalies['url_len'], 
                    color='red', label='Anomálie (Útok)', marker='x', s=50)

        plt.title("AI Detekce Anomálií v Logách")
        plt.xlabel("Index řádku v logu (Časová osa)")
        plt.ylabel("Délka URL (Feature)")
        plt.legend()
        plt.grid(True)

        # Uložíme graf do souboru
        plt.savefig(output_filename)
        print(f"📈 Graf uložen do: {output_filename}")
        plt.close() # Zavřeme plot, aby se neuvolňovala paměť
