import httpx
import os
from app.core.config import settings
from typing import List, Dict, Any

async def fetch_job_offers(url: str, keywords: str, site_url: str) -> List[Dict[str, Any]]:
    """
    Récupère les offres d'emploi en utilisant l'API Search de Jina AI.
    
    Args:
        url (str): L'URL de recherche
        keywords (str): Les mots-clés de recherche
        site_url (str): L'URL du site cible
        
    Returns:
        List[Dict[str, Any]]: Liste des offres d'emploi trouvées
    """
    # Construire la requête de recherche
    search_query = f"{site_url} {keywords}"
    
    # Configuration des en-têtes
    headers = {
        "Authorization": f"Bearer {settings.JINA_API_KEY}",
        "X-Site": site_url,
        "Content-Type": "application/json"
    }
    
    # Données de la requête
    data = {
        "q": search_query
    }
    
    # Effectuer la requête asynchrone
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post("https://s.jina.ai/", json=data, headers=headers)
            response.raise_for_status()
            
            # Retourner les résultats
            result = response.json()
            return result.get("data", [])
        except httpx.HTTPError as e:
            print(f"Erreur lors de la requête à Jina AI: {e}")
            return []
        except Exception as e:
            print(f"Erreur inattendue: {e}")
            return []