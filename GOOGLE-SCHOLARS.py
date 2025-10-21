"""
GOOGLE-SCHOLARS
"""

#!/usr/bin/env python
# coding: utf-8

# In[1]:


from scholarly import scholarly

def buscar_en_google_scholar(query):
    # Buscar artículos en Google Scholar
    search_query = scholarly.search_pubs(query)

    # Limitar los resultados a los primeros 5
    resultados = []
    for i, pub in enumerate(search_query):
        if i == 5:
            break
        resultados.append({
            'título': pub['bib']['title'],
            'autores': pub['bib']['author'],
            'año': pub['bib']['pub_year'],
            'resumen': pub['bib'].get('abstract', 'No disponible')
        })

    return resultados

# Uso de la función para buscar "Inteligencia de negocios"
resultados = buscar_en_google_scholar('Inteligencia de negocios')
for resultado in resultados:
    print(f"Título: {resultado['título']}")
    print(f"Autores: {resultado['autores']}")
    print(f"Año: {resultado['año']}")
    print(f"Resumen: {resultado['resumen']}\n")


# In[ ]:






if __name__ == "__main__":
    pass
