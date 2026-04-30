import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class RecommenderEngine:
    """
    Clase principal que implementa un sistema de recomendación híbrido.

    Este motor combina dos enfoques:
    - Filtrado colaborativo basado en ítems
    - Modelo basado en contenido (simulado)

    A partir de un conjunto de eventos de usuario (interacciones),
    construye una matriz usuario–ítem, calcula similitudes entre productos
    y genera recomendaciones personalizadas.

    Este diseño está orientado a ser:
    - Modular (fácil de extender)
    - Eficiente (uso de estructuras dispersas)
    - Integrable (pensado para APIs como Django REST Framework)
    """

    def __init__(self, data_path="data/events.csv"):
        """
        Constructor del motor de recomendación.

        Parameters
        ----------
        data_path : str
            Ruta al fichero CSV que contiene los eventos de usuario.
            Se espera un formato con columnas:
            - user_id
            - item_id
            - event_type
            - timestamp
        """

        # Carga del dataset de interacciones
        # Cada fila representa una acción de un usuario sobre un ítem
        self.df = pd.read_csv(data_path)

        # Diccionario de pesos para convertir eventos implícitos
        # en señales numéricas de preferencia
        # Este enfoque es habitual en sistemas de recomendación implícitos
        self.event_weights = {
            "view": 1,        # baja intención
            "click": 2,       # interés moderado
            "favorite": 3,    # interés explícito
            "cart": 4,        # intención de compra
            "purchase": 5     # máxima relevancia
        }

        # Preparación de estructuras internas del modelo
        self._prepare()

    ########################
    # PREPARACIÓN DE DATOS #
    ########################

    def _prepare(self):
        """
        Preprocesamiento de los datos y construcción de estructuras
        necesarias para el sistema de recomendación.

        Incluye:
        - Conversión de eventos a pesos
        - Codificación de usuarios e ítems
        - Construcción de la matriz usuario–ítem
        - Cálculo de similitud entre ítems
        """

        # 1. Transformación de eventos en pesos numéricos
        # 
        # Se añade una nueva columna 'weight' que representa
        # la intensidad de la interacción
        self.df["weight"] = self.df["event_type"].map(self.event_weights)

        # 2. Codificación de usuarios e ítems
        # 
        # Se convierten a tipo categórico para obtener índices numéricos
        # necesarios para construir la matriz dispersa
        self.users = self.df["user_id"].astype("category")
        self.items = self.df["item_id"].astype("category")

        # Índices numéricos (enteros) para usuarios e ítems
        self.user_idx = self.users.cat.codes
        self.item_idx = self.items.cat.codes

        # 3. Construcción de matriz usuario–ítem
        # 
        # Se utiliza una matriz dispersa (CSR) para optimizar memoria
        # ya que en sistemas reales la matriz es altamente dispersa
        from scipy.sparse import csr_matrix

        self.user_item_matrix = csr_matrix(
            (self.df["weight"], (self.user_idx, self.item_idx))
        )

        # 4. Cálculo de similitud entre ítems
        # 
        # Se calcula la similitud del coseno entre columnas (ítems)
        # de la matriz usuario–ítem
        self.item_similarity = cosine_similarity(self.user_item_matrix.T)

        # Lista de identificadores de ítems (orden consistente)
        self.item_ids = self.items.cat.categories

        # Diccionario para acceso rápido a similitudes
        # Evita recomputación en tiempo de consulta
        self.sim_dict = {
            self.item_ids[i]: self.item_similarity[i]
            for i in range(len(self.item_ids))
        }

    #########################
    # FILTRADO COLABORATIVO #
    #########################

    def cf_score(self, item):
        """
        Calcula el score basado en filtrado colaborativo para un ítem.

        Este score se obtiene como la media de similitudes del ítem
        respecto a todos los demás.

        Parameters
        ----------
        item : str
            Identificador del ítem

        Returns
        -------
        float
            Score de similitud colaborativa
        """

        # Si el ítem no existe en el modelo, se devuelve 0
        if item not in self.sim_dict:
            return 0

        # Media de similitudes (simplificación del modelo CF)
        return np.mean(self.sim_dict[item])

    #########################################
    # MODELO BASADO EN CONTENIDO (SIMULADO) #
    #########################################

    def cb_score(self, item):
        """
        Calcula el score basado en contenido para un ítem.

        En esta implementación se simula el comportamiento
        reutilizando la similitud, escalada por un factor.

        En un sistema real, aquí se utilizarían características
        del producto (categoría, precio, embeddings, etc.).

        Parameters
        ----------
        item : str

        Returns
        -------
        float
        """

        if item not in self.sim_dict:
            return 0

        # Factor de ajuste para diferenciar del CF
        return np.mean(self.sim_dict[item]) * 0.8

    ##################
    # MODELO HÍBRIDO #
    ##################

    def hybrid_score(self, item, alpha=0.6):
        """
        Combina los scores de los modelos colaborativo y de contenido.

        Fórmula:
            score = α * CF + (1 - α) * CB

        Parameters
        ----------
        item : str
        alpha : float
            Peso del modelo colaborativo (entre 0 y 1)

        Returns
        -------
        float
        """

        cf = self.cf_score(item)
        cb = self.cb_score(item)

        return alpha * cf + (1 - alpha) * cb

    #################################
    # GENERACIÓN DE RECOMENDACIONES #
    #################################

    def recommend(self, user_id, top_k=10, alpha=0.6):
        """
        Genera recomendaciones personalizadas para un usuario.

        El proceso consiste en:
        1. Identificar ítems ya consumidos
        2. Calcular score híbrido para el resto
        3. Ordenar por relevancia
        4. Devolver Top-K

        Parameters
        ----------
        user_id : str
        top_k : int
            Número de recomendaciones a devolver
        alpha : float
            Peso del modelo colaborativo

        Returns
        -------
        list of tuples
            [(item_id, score), ...]
        """

        # Ítems ya vistos por el usuario (evitar recomendarlos)
        seen = self.df[self.df["user_id"] == user_id]["item_id"].unique()

        scores = {}

        # Evaluar todos los ítems disponibles
        for item in self.item_ids:

            # Filtrar ítems ya consumidos
            if item in seen:
                continue

            # Calcular score híbrido
            scores[item] = self.hybrid_score(item, alpha)

        # Ordenar por score descendente
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        # Devolver Top-K
        return ranked[:top_k]
