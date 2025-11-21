import random
from datetime import datetime, timedelta

# --- Configuration ---
stores = ["Maxi", "Metro", "IGA"]
weeks = 52
start_date = datetime(2024, 11, 7)

# --- Catalogue de produits (Données fixes) ---
# Structure: Prix de base pour le format indiqué
products = [
    # --- FRUITS & LÉGUMES ---
    {"item": "Banane", "brand": "", "cat": "Fruit", "base_price": 1.52, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20175355001_KG/fr/1/20175355001_enfr_front_v1_800.png"},
    {"item": "Brocoli", "brand": "", "cat": "Légume", "base_price": 2.99, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/21121560001_EA/fr/1/21121560001_enfr_front_800.png"},
    {"item": "Pommes Gala", "brand": "", "cat": "Fruit", "base_price": 4.39, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20083526001_KG/fr/1/20083526001_enfr_front_800.png"},
    {"item": "Carottes nantaises", "brand": "", "cat": "Légume", "base_price": 2.49, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20106869001_EA/fr/1/20106869001_enfr_front_800.png"},
    {"item": "Oignons jaunes", "brand": "", "cat": "Légume", "base_price": 3.99, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20112667001_EA/fr/1/20112667001_enfr_front_800.png"},
    {"item": "Avocats (filet)", "brand": "", "cat": "Légume", "base_price": 5.99, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20155289001_EA/fr/1/20155289001_enfr_front_800.png"},
    {"item": "Poivrons tricolores", "brand": "Sans Nom", "cat": "Légume", "base_price": 4.99, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20007649001_EA/fr/1/20007649001_enfr_front_800.png"},
    {"item": "Pommes de terre Russet", "brand": "Farmer's Market", "cat": "Légume", "base_price": 3.99, "unit": "lb", "qty": 10, "img": "https://digital.loblaws.ca/PCX/20600981001_EA/fr/1/20600981001_enfr_front_800.png"},
    {"item": "Fraises", "brand": "", "cat": "Fruit", "base_price": 4.99, "unit": "g", "qty": 454, "img": "https://digital.loblaws.ca/PCX/20050198001_EA/fr/1/20050198001_enfr_front_800.png"},
    {"item": "Raisins verts sans pépins", "brand": "", "cat": "Fruit", "base_price": 8.80, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20072688001_KG/fr/1/20072688001_enfr_front_800.png"},
    {"item": "Citrons", "brand": "", "cat": "Fruit", "base_price": 0.99, "unit": "un", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20155417001_EA/fr/1/20155417001_enfr_front_800.png"},

    # --- PRODUITS LAITIERS & OEUFS ---
    {"item": "Lait 2%", "brand": "Québon", "cat": "Produits laitiers", "base_price": 4.59, "unit": "L", "qty": 2, "img": "https://digital.loblaws.ca/PCX/20092676_EA/fr/1/20092676_enfr_front_800.png"},
    {"item": "Beurre salé", "brand": "Lactantia", "cat": "Produits laitiers", "base_price": 8.49, "unit": "g", "qty": 454, "img": "https://digital.loblaws.ca/PCX/20316544001_EA/fr/1/20316544001_enfr_front_800.png"},
    {"item": "Yogourt Vanille", "brand": "Iögo", "cat": "Produits laitiers", "base_price": 3.29, "unit": "g", "qty": 650, "img": "https://digital.loblaws.ca/PCX/20324646001_EA/fr/1/20324646001_enfr_front_800.png"},
    {"item": "Oeufs blancs gros", "brand": "Burnbrae", "cat": "Produits laitiers", "base_price": 5.49, "unit": "un", "qty": 12, "img": "https://digital.loblaws.ca/PCX/20812144001_EA/fr/1/20812144001_enfr_front_800.png"},
    {"item": "Fromage Cheddar fort", "brand": "P'tit Québec", "cat": "Produits laitiers", "base_price": 7.99, "unit": "g", "qty": 400, "img": "https://digital.loblaws.ca/PCX/20320470_EA/fr/1/20320470_enfr_front_800.png"},
    {"item": "Crème à café 10%", "brand": "Québon", "cat": "Produits laitiers", "base_price": 3.19, "unit": "L", "qty": 0.473, "img": "https://digital.loblaws.ca/PCX/20132362_EA/fr/1/20132362_enfr_front_800.png"},
    {"item": "Fromage à la crème", "brand": "Philadelphia", "cat": "Produits laitiers", "base_price": 5.49, "unit": "g", "qty": 250, "img": "https://digital.loblaws.ca/PCX/20628379_EA/fr/1/20628379_enfr_front_800.png"},

    # --- VIANDES & POISSONS ---
    {"item": "Boeuf haché maigre", "brand": "", "cat": "Viande", "base_price": 16.00, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20065685_KG/fr/1/20065685_enfr_front_800.png"},
    {"item": "Poitrine de poulet", "brand": "", "cat": "Viande", "base_price": 22.00, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20708835_KG/fr/1/20708835_enfr_front_800.png"},
    {"item": "Filet de saumon Atlantique", "brand": "", "cat": "Poisson", "base_price": 29.00, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20000245_KG/fr/1/20000245_enfr_front_800.png"},
    {"item": "Bacon", "brand": "Schneiders", "cat": "Viande", "base_price": 8.99, "unit": "g", "qty": 375, "img": "https://digital.loblaws.ca/PCX/20302280_EA/fr/1/20302280_enfr_front_800.png"},
    {"item": "Tofu Ferme", "brand": "Sunrise", "cat": "Viande", "base_price": 2.99, "unit": "g", "qty": 454, "img": "https://digital.loblaws.ca/PCX/20060263_EA/fr/1/20060263_enfr_front_800.png"},
    {"item": "Saucisses Italiennes", "brand": "Johnsonville", "cat": "Viande", "base_price": 6.99, "unit": "g", "qty": 375, "img": "https://digital.loblaws.ca/PCX/20316272_EA/fr/1/20316272_enfr_front_800.png"},
    {"item": "Côtelettes de porc", "brand": "", "cat": "Viande", "base_price": 11.00, "unit": "kg", "qty": 1, "img": "https://digital.loblaws.ca/PCX/20809121_KG/fr/1/20809121_enfr_front_800.png"},
    {"item": "Jambon Fumé Forêt Noire", "brand": "Schneiders", "cat": "Charcuterie", "base_price": 6.49, "unit": "g", "qty": 175, "img": "https://digital.loblaws.ca/PCX/20311187_EA/fr/1/20311187_enfr_front_800.png"},

    # --- BOULANGERIE & DÉJEUNER ---
    {"item": "Pain blanc tranché", "brand": "Pom", "cat": "Boulangerie", "base_price": 3.99, "unit": "g", "qty": 675, "img": "https://digital.loblaws.ca/PCX/21357392_EA/fr/1/21357392_enfr_front_800.png"},
    {"item": "Bagels Sésame", "brand": "L'Ancetre", "cat": "Boulangerie", "base_price": 4.49, "unit": "un", "qty": 6, "img": "https://digital.loblaws.ca/PCX/21217732_EA/fr/1/21217732_enfr_front_800.png"},
    {"item": "Tortillas Original", "brand": "Casa Mendosa", "cat": "Boulangerie", "base_price": 3.99, "unit": "un", "qty": 10, "img": "https://digital.loblaws.ca/PCX/20963669_EA/fr/1/20963669_enfr_front_800.png"},
    {"item": "Beurre d'arachide crémeux", "brand": "Kraft", "cat": "Déjeuner", "base_price": 6.49, "unit": "g", "qty": 1000, "img": "https://digital.loblaws.ca/PCX/20303357_EA/fr/1/20303357_enfr_front_800.png"},
    {"item": "Café Torréfaction originale", "brand": "Maxwell House", "cat": "Déjeuner", "base_price": 11.99, "unit": "g", "qty": 925, "img": "https://digital.loblaws.ca/PCX/20322438_EA/fr/1/20322438_enfr_front_800.png"},
    {"item": "Céréales Cheerios Miel", "brand": "General Mills", "cat": "Déjeuner", "base_price": 5.99, "unit": "g", "qty": 430, "img": "https://digital.loblaws.ca/PCX/21444075_EA/fr/1/21444075_enfr_front_800.png"},
    {"item": "Sirop d'érable", "brand": "Bic", "cat": "Déjeuner", "base_price": 8.99, "unit": "ml", "qty": 540, "img": "https://digital.loblaws.ca/PCX/20093644_EA/fr/1/20093644_enfr_front_800.png"},
    {"item": "Confiture de Fraises", "brand": "Bonne Maman", "cat": "Déjeuner", "base_price": 6.49, "unit": "ml", "qty": 250, "img": "https://digital.loblaws.ca/PCX/20319828_EA/fr/1/20319828_enfr_front_800.png"},

    # --- ÉPICERIE (GARDE-MANGER) ---
    {"item": "Craquelins Vinta", "brand": "Dare", "cat": "Grignotines", "base_price": 3.50, "unit": "g", "qty": 225, "img": "https://digital.loblaws.ca/PCX/21520701_EA/fr/1/5565363214_fr_front_centre_marketing_GS1_Ecommerce_800.png"},
    {"item": "Soupe Tomates", "brand": "Campbell's", "cat": "Conserves", "base_price": 1.29, "unit": "ml", "qty": 284, "img": "https://digital.loblaws.ca/PCX/20301355001_EA/fr/1/20301355001_enfr_front_800.png"},
    {"item": "Jus d'orange", "brand": "Tropicana", "cat": "Jus", "base_price": 6.99, "unit": "L", "qty": 2.63, "img": "https://digital.loblaws.ca/PCX/20808238_EA/fr/1/20808238_enfr_front_800.png"},
    {"item": "Spaghetti", "brand": "Catelli", "cat": "Épicerie", "base_price": 2.99, "unit": "g", "qty": 500, "img": "https://digital.loblaws.ca/PCX/21104046_EA/fr/1/21104046_enfr_front_800.png"},
    {"item": "Riz Basmati", "brand": "Tilda", "cat": "Épicerie", "base_price": 9.99, "unit": "g", "qty": 900, "img": "https://digital.loblaws.ca/PCX/20015031_EA/fr/1/20015031_enfr_front_800.png"},
    {"item": "Huile de Canola", "brand": "Sans Nom", "cat": "Épicerie", "base_price": 9.49, "unit": "L", "qty": 3, "img": "https://digital.loblaws.ca/PCX/20046882_EA/fr/1/20046882_enfr_front_800.png"},
    {"item": "Ketchup aux tomates", "brand": "Heinz", "cat": "Condiments", "base_price": 5.79, "unit": "ml", "qty": 1000, "img": "https://digital.loblaws.ca/PCX/20307468_EA/fr/1/20307468_enfr_front_800.png"},
    {"item": "Macaroni au fromage", "brand": "Kraft Dinner", "cat": "Épicerie", "base_price": 1.99, "unit": "g", "qty": 225, "img": "https://digital.loblaws.ca/PCX/20312972001_EA/fr/1/20312972001_enfr_front_800.png"},
    {"item": "Sauce BBQ", "brand": "St-Hubert", "cat": "Condiments", "base_price": 3.49, "unit": "ml", "qty": 398, "img": "https://digital.loblaws.ca/PCX/20321638_EA/fr/1/20321638_enfr_front_800.png"},
    {"item": "Thon pâle dans l'eau", "brand": "Clover Leaf", "cat": "Conserves", "base_price": 1.79, "unit": "g", "qty": 170, "img": "https://digital.loblaws.ca/PCX/20321689_EA/fr/1/20321689_enfr_front_800.png"},
    {"item": "Sauce pour pâtes Tomate/Basilic", "brand": "Classico", "cat": "Épicerie", "base_price": 4.29, "unit": "ml", "qty": 650, "img": "https://digital.loblaws.ca/PCX/20297064001_EA/fr/1/20297064001_enfr_front_800.png"},
    {"item": "Farine tout usage", "brand": "Five Roses", "cat": "Cuisine", "base_price": 5.99, "unit": "kg", "qty": 2.5, "img": "https://digital.loblaws.ca/PCX/20067717_EA/fr/1/20067717_enfr_front_800.png"},
    {"item": "Sucre blanc granulé", "brand": "Lantic", "cat": "Cuisine", "base_price": 2.99, "unit": "kg", "qty": 2, "img": "https://digital.loblaws.ca/PCX/20072821_EA/fr/1/20072821_enfr_front_800.png"},

    # --- GRIGNOTINES & SNACKS ---
    {"item": "Croustilles Nature", "brand": "Lays", "cat": "Grignotines", "base_price": 4.49, "unit": "g", "qty": 235, "img": "https://digital.loblaws.ca/PCX/21096214_EA/fr/1/21096214_enfr_front_800.png"},
    {"item": "Biscuits Sandwich", "brand": "Oreo", "cat": "Grignotines", "base_price": 3.99, "unit": "g", "qty": 303, "img": "https://digital.loblaws.ca/PCX/21046312_EA/fr/1/21046312_enfr_front_800.png"},
    {"item": "Barres tendres Avoine et Miel", "brand": "Val Nature", "cat": "Grignotines", "base_price": 3.49, "unit": "g", "qty": 230, "img": "https://digital.loblaws.ca/PCX/20308680001_EA/fr/1/20308680001_enfr_front_800.png"},

    # --- SURGELÉS ---
    {"item": "Pizza Pepperoni", "brand": "Delissio", "cat": "Surgelés", "base_price": 7.49, "unit": "g", "qty": 550, "img": "https://digital.loblaws.ca/PCX/21358234_EA/fr/1/21358234_enfr_front_800.png"},
    {"item": "Mélange de légumes", "brand": "Arctic Gardens", "cat": "Surgelés", "base_price": 4.29, "unit": "g", "qty": 750, "img": "https://digital.loblaws.ca/PCX/20325043001_EA/fr/1/20325043001_enfr_front_800.png"},
    {"item": "Crème glacée Vanille", "brand": "Coaticook", "cat": "Surgelés", "base_price": 6.99, "unit": "L", "qty": 2, "img": "https://digital.loblaws.ca/PCX/20317412001_EA/fr/1/20317412001_enfr_front_800.png"},
    {"item": "Frites coupe ondulée", "brand": "Cavendish", "cat": "Surgelés", "base_price": 4.49, "unit": "g", "qty": 750, "img": "https://digital.loblaws.ca/PCX/20311131_EA/fr/1/20311131_enfr_front_800.png"},

    # --- BOISSONS & HYGIÈNE ---
    {"item": "Boissons gazeuses (12 canettes)", "brand": "Coca-Cola", "cat": "Boissons", "base_price": 7.49, "unit": "un", "qty": 12, "img": "https://digital.loblaws.ca/PCX/20302270001_EA/fr/1/20302270001_enfr_front_800.png"},
    {"item": "Eau de source", "brand": "Naya", "cat": "Boissons", "base_price": 3.99, "unit": "un", "qty": 24, "img": "https://digital.loblaws.ca/PCX/20344925_C24/fr/1/20344925_enfr_front_800.png"},
    {"item": "Papier hygiénique (12 rouleaux)", "brand": "Cashmere", "cat": "Hygiène", "base_price": 9.99, "unit": "un", "qty": 12, "img": "https://digital.loblaws.ca/PCX/20884150001_EA/fr/1/20884150001_enfr_front_800.png"},
    {"item": "Savon à vaisselle", "brand": "Dawn", "cat": "Hygiène", "base_price": 2.99, "unit": "ml", "qty": 473, "img": "https://digital.loblaws.ca/PCX/21185433_EA/fr/1/21185433_enfr_front_800.png"}
]

# print("store_name;item;brand;categorie;unit_price;unit;quantity;date;url_image")

# --- Génération avec sortie CSV ---

# 1. Définissez le nom du fichier CSV de sortie
FILE_NAME = "donnees_prix.csv"

# 2. Ouvrez le fichier de sortie AVANT la boucle de génération
# 'w' pour écrire (écrase le contenu existant).
# encoding='utf-8' et newline='' sont recommandés.
with open(FILE_NAME, 'w', encoding='utf-8', newline='') as f:
    
    # Écrire l'en-tête (une seule fois)
    header = "store_name;item;brand;categorie;unit_price;unit;quantity;date;URL_image\n"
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