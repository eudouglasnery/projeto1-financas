def calculate_return(data):
    return data.pct_change().dropna()

def calculate_jumps_average(data):
    jumps = data.diff().dropna()
    return jumps.mean()