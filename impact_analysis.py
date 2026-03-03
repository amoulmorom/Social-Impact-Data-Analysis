import math

def calculate_impact_score(participants, success_rate):
    """
    Calcola un punteggio di impatto basato sui partecipanti e il tasso di successo.
    """
    if participants <= 0:
        return 0
    # Logica per pesare l'impatto sociale
    score = (participants * success_rate) / math.sqrt(participants)
    return round(score, 2)

if __name__ == "__main__":
    # Esempio per il progetto FIKIRI
    print(f"Impact Score: {calculate_impact_score(1500, 0.85)}")
