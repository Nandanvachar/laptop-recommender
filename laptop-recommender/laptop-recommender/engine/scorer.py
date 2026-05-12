import pandas as pd

def calculate_performance_score(processor_score, ram_gb, storage_type):
    # RAM score: 8GB=40, 16GB=70, 32GB=100
    if ram_gb <= 8:
        ram_score = 40
    elif ram_gb <= 16:
        ram_score = 70
    else:
        ram_score = 100
        
    # Storage score: NVMe=100, SSD=70, HDD=30
    if storage_type == 'NVMe SSD':
        storage_score = 100
    elif storage_type == 'SSD':
        storage_score = 70
    else:
        storage_score = 30
        
    # Weighted average
    return (processor_score * 0.50) + (ram_score * 0.30) + (storage_score * 0.20)

def calculate_display_score(display_type, refresh_rate_hz, display_size_inch):
    # Panel: OLED=100, AMOLED=95, IPS=70, TN=40
    if display_type == 'OLED':
        panel_score = 100
    elif display_type == 'AMOLED':
        panel_score = 95
    elif display_type == 'IPS':
        panel_score = 70
    else:
        panel_score = 40
        
    # Refresh rate: 144=100, 120=80, 90=60, 60=40
    if refresh_rate_hz >= 144:
        rr_score = 100
    elif refresh_rate_hz >= 120:
        rr_score = 80
    elif refresh_rate_hz >= 90:
        rr_score = 60
    else:
        rr_score = 40
        
    # Size normalized (assume 13.3 is 60, 14 is 75, 15.6 is 90, 16 is 100 for simplicity)
    if display_size_inch <= 13.3:
        size_score = 60
    elif display_size_inch <= 14:
        size_score = 75
    elif display_size_inch <= 15.6:
        size_score = 90
    else:
        size_score = 100
        
    return (panel_score * 0.50) + (rr_score * 0.30) + (size_score * 0.20)

def calculate_battery_score(real_battery_backup_hrs):
    # Normalize to 0-100 (max=14hrs)
    score = (real_battery_backup_hrs / 14.0) * 100
    return min(100, score)

def calculate_value_score(performance_score, price_inr):
    # Price normalized: 30000 -> 1.0 (min), 250000 -> 8.33
    normalized_price = price_inr / 30000.0
    score = (performance_score / normalized_price) * 1.5 # Adjusted scaling
    return min(100, score)

def calculate_trust_score(user_review_score, youtuber_score):
    # user_review_score max 5, youtuber_score max 10
    user_norm = (user_review_score / 5.0) * 100
    yt_norm = (youtuber_score / 10.0) * 100
    return (user_norm + yt_norm) / 2.0

def calculate_final_score(row):
    perf_score = calculate_performance_score(row['processor_benchmark_score'], row['ram_gb'], row['storage_type'])
    disp_score = calculate_display_score(row['display_type'], row['refresh_rate_hz'], row['display_size_inch'])
    batt_score = calculate_battery_score(row['real_battery_backup_hrs'])
    val_score = calculate_value_score(perf_score, row['price_inr'])
    trst_score = calculate_trust_score(row['user_review_score'], row['youtuber_score'])
    
    # Weights: performance 35% + display 20% + battery 20% + value 15% + trust 10%
    final_score = (perf_score * 0.35) + (disp_score * 0.20) + (batt_score * 0.20) + (val_score * 0.15) + (trst_score * 0.10)
    
    return pd.Series({
        'perf_score': round(perf_score, 1),
        'disp_score': round(disp_score, 1),
        'batt_score': round(batt_score, 1),
        'val_score': round(val_score, 1),
        'trst_score': round(trst_score, 1),
        'final_score': round(final_score, 1)
    })
