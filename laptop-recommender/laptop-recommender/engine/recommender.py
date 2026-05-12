import pandas as pd
from engine.scorer import calculate_final_score

def get_recommendations(df, min_price, max_price, use_case, min_ram, min_battery, display_prefs, sort_by):
    # 1. Budget filter
    filtered = df[(df['price_inr'] >= min_price) & (df['price_inr'] <= max_price)]
    
    # 2. Use case filter
    if use_case != 'All':
        filtered = filtered[filtered['use_case'] == use_case]
        
    # 3. RAM filter
    if min_ram != 'Any':
        ram_val = int(min_ram.replace('GB', ''))
        filtered = filtered[filtered['ram_gb'] >= ram_val]
        
    # 4. Battery filter
    filtered = filtered[filtered['real_battery_backup_hrs'] >= min_battery]
    
    # 5. Display filter
    if len(display_prefs) > 0:
        filtered = filtered[filtered['display_type'].isin(display_prefs)]
        
    if len(filtered) == 0:
        return filtered
        
    # 6. Score remaining laptops
    scores_df = filtered.apply(calculate_final_score, axis=1)
    scored_df = pd.concat([filtered, scores_df], axis=1)
    
    # 7. Sort
    if sort_by == 'Best Match':
        scored_df = scored_df.sort_values(by='final_score', ascending=False)
    elif sort_by == 'Price Low-High':
        scored_df = scored_df.sort_values(by='price_inr', ascending=True)
    elif sort_by == 'Performance':
        scored_df = scored_df.sort_values(by='perf_score', ascending=False)
    elif sort_by == 'Battery':
        scored_df = scored_df.sort_values(by='batt_score', ascending=False)
        
    return scored_df
