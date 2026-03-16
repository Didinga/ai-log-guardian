import pandas as pd
import re

class LogParser:
    def __init__(self, filepath):
        self.filepath = filepath

    def parse(self):
        # Regulární výraz pro rozsekání řádku logu (standardní Apache/Nginx formát)
        regex = r'(?P<ip>\S+) - - \[(?P<time>.*?)\] "(?P<method>\S+) (?P<url>\S+) HTTP\/1.1" (?P<status>\d+) (?P<size>\d+)'
        
        parsed_data = []
        with open(self.filepath, 'r') as f:
            for line in f:
                match = re.match(regex, line)
                if match:
                    parsed_data.append(match.groupdict())

        df = pd.DataFrame(parsed_data)
        
        # Převod na čísla, aby s tím AI mohla pracovat
        df['status'] = df['status'].astype(int)
        df['size'] = df['size'].astype(int)
        
        return self.extract_features(df)

    def extract_features(self, df):
        """Tady se děje ta magie - měníme text na čísla."""
        # 1. Délka URL
        df['url_len'] = df['url'].apply(len)
        
        # 2. Počet podezřelých znaků (SQLi/XSS indikátory)
        df['special_chars'] = df['url'].apply(lambda x: sum(x.count(c) for c in ["'", ";", "-", "(", ")", "<", ">"]))
        
        # 3. Příznak, zda jde o POST metodu (časté u Brute Force)
        df['is_post'] = df['method'].apply(lambda x: 1 if x == "POST" else 0)
        
        # Pro model vrátíme jen číselné sloupce
        features = df[['status', 'size', 'url_len', 'special_chars', 'is_post']]
        return features, df  # Vracíme features pro AI a původní df pro zobrazení výsledků
