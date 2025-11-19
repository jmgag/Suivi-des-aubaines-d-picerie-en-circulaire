import random
from datetime import datetime, timedelta

# --- Configuration ---
stores = ["Maxi", "Metro", "IGA"]
weeks = 15
start_date = datetime(2025, 6, 5)

# --- Catalogue de produits (Données fixes) ---
# Structure: Prix de base pour le format indiqué
products = [
    # Fruits & Légumes (Souvent au kg ou à l'unité)
    {"item": "Banane", "brand": "", "cat": "Fruit", "base_price": 1.52, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20175355001_KG/fr/1/20175355001_enfr_front_v1_800.png"},
    {"item": "Brocoli", "brand": "", "cat": "Légume", "base_price": 2.99, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/21121560001_EA/fr/1/21121560001_enfr_front_800.png"},
    
    # Produits laitiers (L, g)
    {"item": "Lait 2%", "brand": "Québon", "cat": "Produits laitiers", "base_price": 4.59, "unit": "L", "qty": 2, "img": "https://digital.loblaws.ca/PCX/20092676_EA/fr/1/20092676_enfr_front_800.png"},
    {"item": "Beurre salé", "brand": "Lactantia", "cat": "Produits laitiers", "base_price": 8.49, "unit": "g", "qty": 454, "img": "https://digital.loblaws.ca/PCX/20316544001_EA/fr/1/20316544001_enfr_front_800.png"},
    {"item": "Yogourt Vanille", "brand": "Iögo", "cat": "Produits laitiers", "base_price": 3.29, "unit": "g", "qty": 650, "img": "https://digital.loblaws.ca/PCX/20324646001_EA/fr/1/20324646001_enfr_front_800.png"},

    # Viandes (Prix au kg simulé ici pour 1kg)
    {"item": "Boeuf haché maigre", "brand": "", "cat": "Viande", "base_price": 16.00, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20065685_KG/fr/1/20065685_enfr_front_800.png"},
    {"item": "Poitrine de poulet", "brand": "", "cat": "Viande", "base_price": 22.00, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20708835_KG/fr/1/20708835_enfr_front_800.png"},

    # Épicerie (g, ml)
    {"item": "Craquelins Vinta", "brand": "Dare", "cat": "Grignotines", "base_price": 3.50, "unit": "g", "qty": 225, "img": "https://digital.loblaws.ca/PCX/21520701_EA/fr/1/5565363214_fr_front_centre_marketing_GS1_Ecommerce_800.png"},
    {"item": "Soupe Tomates", "brand": "Campbell's", "cat": "Conserves", "base_price": 1.29, "unit": "ml", "qty": 284, "img": "https://digital.loblaws.ca/PCX/20301355001_EA/fr/1/20301355001_enfr_front_800.png"},
    {"item": "Jus d'orange", "brand": "Tropicana", "cat": "Jus", "base_price": 6.99, "unit": "L", "qty": 2.63, "img": "https://digital.loblaws.ca/PCX/20808238_EA/fr/1/20808238_enfr_front_800.png"},
    {"item": "Spaghetti", "brand": "Catelli", "cat": "Épicerie", "base_price": 2.99, "unit": "g", "qty": 500, "img": "https://digital.loblaws.ca/PCX/21104046_EA/fr/1/21104046_enfr_front_800.png"},
    {"item": "Pain blanc tranché", "brand": "Pom", "cat": "Boulangerie", "base_price": 3.99, "unit": "g", "qty": 675, "img": "https://digital.loblaws.ca/PCX/21357392_EA/fr/1/21357392_enfr_front_800.png"}
]

print("store_name;item;brand;categorie;unit_price;unit;quantity;date;url_image")

# --- Génération avec sortie CSV ---

# 1. Définissez le nom du fichier CSV de sortie
FILE_NAME = "donnees_prix.csv"

# 2. Ouvrez le fichier de sortie AVANT la boucle de génération
# 'w' pour écrire (écrase le contenu existant).
# encoding='utf-8' et newline='' sont recommandés.
with open(FILE_NAME, 'w', encoding='utf-8', newline='') as f:
    
    # Écrire l'en-tête (une seule fois)
    header = "Magasin;Produit;Marque;Catégorie;Prix Final;Unité;Quantité;Date;Image\n"
    f.write(header)

    # Démarrage de la boucle de génération
    for week in range(weeks):
        current_date = start_date + timedelta(weeks=week)
        date_str = current_date.strftime("%Y-%m-%d")
        
        for store in stores:
            for p in products:
                # Logique de prix (Votre logique inchangée)
                store_mod = 1.0 if store == "Maxi" else 1.08
                is_sale = random.random() < 0.3
                sale_factor = random.uniform(0.70, 0.85) if is_sale else random.uniform(0.98, 1.05)
                final_price = round(p["base_price"] * store_mod * sale_factor, 2)
                
                # 3. Formater la ligne
                # Utilisation du point-virgule (;) comme séparateur pour le format CSV canadien/européen
                row = f"{store};{p['item']};{p['brand']};{p['cat']};{final_price};{p['unit']};{p['qty']};{date_str};{p['img']}\n"
                
                # 4. Écrire la ligne dans le fichier au lieu de l'imprimer
                f.write(row)

print(f"\n✅ Génération terminée. Les données se trouvent dans le fichier : {FILE_NAME}")