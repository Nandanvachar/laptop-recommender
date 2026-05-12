import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)

def generate_laptops(num_laptops=60):
    brands = ['Dell', 'HP', 'Lenovo', 'Asus', 'Acer', 'Apple', 'MSI']
    use_cases = ['Student', 'Office', 'Gaming', 'Creative', 'Business']
    display_types = ['TN', 'IPS', 'OLED', 'AMOLED']
    storage_types = ['HDD', 'SSD', 'NVMe SSD']
    processors = ['Intel i5', 'Intel i7', 'Intel i9', 'AMD Ryzen 5', 'AMD Ryzen 7', 'Apple M2', 'Apple M3']
    
    data = []
    
    for i in range(num_laptops):
        brand = np.random.choice(brands)
        year = np.random.choice([2021, 2022, 2023, 2024])
        use_case = np.random.choice(use_cases)
        
        # Logic to assign specs roughly based on use case
        if use_case == 'Gaming':
            ram = np.random.choice([16, 32])
            storage = np.random.choice([512, 1000])
            storage_type = 'NVMe SSD'
            processor = np.random.choice(['Intel i7', 'Intel i9', 'AMD Ryzen 7'])
            display = np.random.choice(['IPS', 'OLED', 'AMOLED'])
            refresh_rate = np.random.choice([120, 144])
            price = np.random.randint(80000, 250000)
            weight = np.round(np.random.uniform(2.0, 3.5), 2)
            battery_wh = np.random.randint(60, 99)
            real_battery = np.random.randint(3, 6)
        elif use_case == 'Creative':
            ram = np.random.choice([16, 32])
            storage = np.random.choice([512, 1000])
            storage_type = np.random.choice(['SSD', 'NVMe SSD'])
            if brand == 'Apple':
                processor = np.random.choice(['Apple M2', 'Apple M3'])
            else:
                processor = np.random.choice(['Intel i7', 'Intel i9', 'AMD Ryzen 7'])
            display = np.random.choice(['OLED', 'AMOLED', 'IPS'])
            refresh_rate = np.random.choice([60, 90, 120])
            price = np.random.randint(90000, 250000)
            weight = np.round(np.random.uniform(1.4, 2.2), 2)
            battery_wh = np.random.randint(60, 99)
            real_battery = np.random.randint(5, 10)
        elif use_case == 'Student':
            ram = np.random.choice([8, 16])
            storage = np.random.choice([256, 512])
            storage_type = np.random.choice(['HDD', 'SSD'])
            if brand == 'Apple':
                processor = 'Apple M2'
                price = np.random.randint(80000, 120000)
            else:
                processor = np.random.choice(['Intel i5', 'AMD Ryzen 5'])
                price = np.random.randint(30000, 70000)
            display = np.random.choice(['TN', 'IPS'])
            refresh_rate = 60
            weight = np.round(np.random.uniform(1.2, 1.8), 2)
            battery_wh = np.random.randint(40, 60)
            real_battery = np.random.randint(5, 9)
        elif use_case == 'Office':
            ram = np.random.choice([8, 16])
            storage = np.random.choice([256, 512])
            storage_type = np.random.choice(['SSD', 'NVMe SSD'])
            if brand == 'Apple':
                processor = 'Apple M2'
            else:
                processor = np.random.choice(['Intel i5', 'Intel i7', 'AMD Ryzen 5'])
            display = 'IPS'
            refresh_rate = 60
            price = np.random.randint(40000, 90000)
            weight = np.round(np.random.uniform(1.2, 1.8), 2)
            battery_wh = np.random.randint(45, 70)
            real_battery = np.random.randint(6, 12)
        else: # Business
            ram = np.random.choice([16, 32])
            storage = np.random.choice([512, 1000])
            storage_type = 'NVMe SSD'
            if brand == 'Apple':
                processor = np.random.choice(['Apple M2', 'Apple M3'])
            else:
                processor = np.random.choice(['Intel i7', 'AMD Ryzen 7'])
            display = np.random.choice(['IPS', 'OLED'])
            refresh_rate = np.random.choice([60, 90])
            price = np.random.randint(80000, 180000)
            weight = np.round(np.random.uniform(1.1, 1.5), 2)
            battery_wh = np.random.randint(50, 80)
            real_battery = np.random.randint(8, 14)

        model = f"{brand} {use_case}Book {year}"

        # Mock processor benchmark scores
        proc_scores = {
            'Intel i5': np.random.randint(50, 65),
            'Intel i7': np.random.randint(65, 85),
            'Intel i9': np.random.randint(85, 100),
            'AMD Ryzen 5': np.random.randint(55, 70),
            'AMD Ryzen 7': np.random.randint(75, 90),
            'Apple M2': np.random.randint(80, 95),
            'Apple M3': np.random.randint(90, 100)
        }
        processor_score = proc_scores[processor]
        
        display_size = np.random.choice([13.3, 14, 15.6, 16])
        
        user_score = np.round(np.random.uniform(2.5, 5.0), 1)
        youtuber_score = np.round(np.random.uniform(6.0, 10.0), 1)
        
        data.append([
            brand, model, year, price, ram, storage, storage_type,
            processor, processor_score, display, display_size, refresh_rate,
            battery_wh, real_battery, user_score, youtuber_score, use_case, weight
        ])

    columns = [
        'brand', 'model', 'year', 'price_inr', 'ram_gb', 'storage_gb', 'storage_type',
        'processor', 'processor_benchmark_score', 'display_type', 'display_size_inch',
        'refresh_rate_hz', 'battery_wh', 'real_battery_backup_hrs', 'user_review_score',
        'youtuber_score', 'use_case', 'weight_kg'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/laptops.csv', index=False)
    print("Generated 60 laptops and saved to data/laptops.csv")

if __name__ == "__main__":
    generate_laptops()
