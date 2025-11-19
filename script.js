// Importez le client que vous venez de créer
import { supabase } from './supabaseClient.js'

// Exemple : lire toutes les données d'une table "produits"
async function getProduits() {
  
  const { data, error } = await supabase
    .from('itemCirculaire')
    .select('*')      // '*' signifie "toutes les colonnes"

  if (error) {
    console.error("Erreur:", error)
  } else {
    console.log("Données reçues:", data)
  }
}

// Appelez la fonction
getProduits();