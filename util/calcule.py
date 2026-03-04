from scipy.spatial import distance

def distanta_manhattan_manual(vector1, vector2):
    """Calculeaza distanta Manhattan manual. 

    Args:
        vector1 (list): Prima lista de numere.
        vector2 (list): A doua lista de numere.

    Returns:
        float: Suma diferentelor absolute dintre componente.
    """
    # Formula: d(X,Y) = suma din |Xi - Yi|
    distanta = sum(abs(a - b) for a, b in zip(vector1, vector2))
    return float(distanta)

def distanta_manhattan_scipy(vector1, vector2):
    """Calculeaza distanta Manhattan folosind biblioteca scipy. 

    Args:
        vector1 (list): Primul vector.
        vector2 (list): Al doilea vector.

    Returns:
        float: Distanta calculata prin functia cityblock. 
    """
    return float(distance.cityblock(vector1, vector2))