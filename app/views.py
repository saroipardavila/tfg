from django.http import JsonResponse
from app.services import RecommenderEngine

# Instancia global del motor de recomendación.
# Se inicializa una única vez para evitar recomputaciones costosas
engine = RecommenderEngine()

def recommend(request, user_id):
    """
    Endpoint HTTP que genera recomendaciones personalizadas para un usuario.

    Este endpoint recibe un identificador de usuario y parámetros opcionales
    (top_k y alpha), invoca el motor de recomendación y devuelve una lista
    de ítems recomendados ordenados por relevancia.

    Parámetros (query params):
    - top_k: número de recomendaciones a devolver (por defecto 10)
    - alpha: peso del modelo híbrido (por defecto 0.6)

    Respuesta:
    JSON con la estructura:
    {
        "user_id": str,
        "recommendations": [
            {"item_id": str, "score": float},
            ...
        ]
    }
    """

    # Parámetros de configuración del modelo (con valores por defecto)
    top_k = int(request.GET.get("top_k", 10))
    alpha = float(request.GET.get("alpha", 0.6))

    # Generación de recomendaciones mediante el motor
    recommendations = engine.recommend(
        user_id=user_id,
        top_k=top_k,
        alpha=alpha
    )

    # Serialización de la salida a formato JSON-friendly
    response = [
        {"item_id": item, "score": float(score)}
        for item, score in recommendations
    ]

    # Respuesta HTTP en formato JSON
    return JsonResponse({
        "user_id": user_id,
        "recommendations": response
    })
