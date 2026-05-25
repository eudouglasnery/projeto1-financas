import numpy as np


def calculate_return(data):
    return data.pct_change().dropna()

def calculate_jumps_average(data):
    jumps = []

    for i in range(1, len(data)):
        jumps.append(data[i] / data[i-1])

    return sum(jumps) / len(jumps)

def calculate_avarage_growth(s_0, avarage, n=120):
    l = [s_0]
    for i in range(n):
        l.append(l[-1] * avarage)
    return l



def simulate_path(s0, m, sigma, n=120):
    path = [s0]

    for _ in range(n):
        jump = np.random.normal(m, sigma)

        path.append(path[-1] * jump)

    return path