def format_inr(amount):
    """Format number to Indian Rupee format."""
    s = str(int(amount))
    if len(s) > 3:
        s = s[:-3] + ',' + s[-3:]
    if len(s) > 6:
        s = s[:-6] + ',' + s[-6:]
    if len(s) > 9:
        s = s[:-9] + ',' + s[-9:]
    return f"₹{s}"

def render_stars(score):
    """Convert a score (out of 5) to a star rating string."""
    full_stars = int(score)
    half_star = 1 if score - full_stars >= 0.5 else 0
    empty_stars = 5 - full_stars - half_star
    return "★" * full_stars + ("½" if half_star else "") + "☆" * empty_stars

def get_color_for_score(score):
    """Return color hex code based on score value."""
    if score >= 75:
        return "#28a745" # Green
    elif score >= 50:
        return "#ffc107" # Yellow
    else:
        return "#dc3545" # Red
