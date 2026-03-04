from util.calcule import distanta_manhattan_manual, distanta_manhattan_scipy

def citeste_vectori(nume_fisier):
    """Citeste doi vectori dintr-un fisier text."""
    with open(nume_fisier, 'r') as f:
        linii = f.readlines()
        v1 = [float(x) for x in linii[0].split()]
        v2 = [float(x) for x in linii[1].split()]
    return v1, v2

if __name__ == "__main__":
    try:
        # 1. Citim datele 
        vec1, vec2 = citeste_vectori("date.txt")
        
        # 2. Calculam manual 
        d_manual = distanta_manhattan_manual(vec1, vec2)
        
        # 3. Calculam cu scipy 
        d_scipy = distanta_manhattan_scipy(vec1, vec2)
        
        # 4. Afisam rezultatele
        print(f"Vector 1: {vec1}")
        print(f"Vector 2: {vec2}")
        print("-" * 20)
        print(f"Distanta Manhattan (Manual): {d_manual}")
        print(f"Distanta Manhattan (Scipy): {d_scipy}")
        
    except FileNotFoundError:
        print("Eroare: Fisierul 'date.txt' nu a fost gasit!")
    except Exception as e:
        print(f"A aparut o eroare: {e}")