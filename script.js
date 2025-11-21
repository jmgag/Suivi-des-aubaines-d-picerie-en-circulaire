import { supabase } from './supabaseClient.js';

/* ==========================================
   1. SÉLECTION DU DOM (Cache)
   On récupère tous les éléments une seule fois au début.
   ========================================== */
   const els = {
    loading: document.getElementById('loading'),
    errorMsg: document.getElementById('error-message'),
    container: document.getElementById('items-container'),
    filters: {
        store: document.getElementById('filter-store'),
        category: document.getElementById('filter-category'),
        brand: document.getElementById('filter-brand'),
    },
    // --- NOUVEAU : Éléments d'authentification ---
    auth: {
        modal: document.getElementById('auth-modal'),
        form: document.getElementById('auth-form'),
        email: document.getElementById('email'),
        password: document.getElementById('password'),
        error: document.getElementById('auth-error'),
        navBtn: document.getElementById('nav-auth'),
        navCart: document.getElementById('nav-cart'),
        switchBtn: document.getElementById('switch-mode-btn'),
        submitBtn: document.getElementById('auth-submit-btn'),
        title: document.getElementById('modal-title'),
        switchText: document.getElementById('switch-text')
    },

    cart: {
      section: document.getElementById('cart-section'),
      container: document.getElementById('cart-items'),
      total: document.getElementById('cart-total'),
      mainView: document.querySelector('.items-grid'), // ou l'ID de votre conteneur principal d'aubaines
      filters: document.querySelector('.filters') // pour cacher les filtres aussi
    }
};

/* ==========================================
   2. ÉTAT DE L'APPLICATION (State)
   ========================================== */
   let allItems = [];
   let filteredItems = [];

   let currentUser = null;
   let isLoginMode = true;

/* ==========================================
   3. FONCTIONS (LOGIQUE & FETCH)
   ========================================== */

// Gérer l'affichage selon l'état de connexion
function updateAuthUI(session) {
  currentUser = session ? session.user : null;

  if (currentUser) {
      els.auth.navBtn.innerHTML = '<a href="#" id="logout-btn">Déconnexion</a>';
      els.auth.navCart.style.display = 'block';
      els.auth.modal.style.display = 'none';
      
      // Attacher l'événement de déconnexion dynamiquement
      document.getElementById('logout-btn').addEventListener('click', async (e) => {
          e.preventDefault();
          await supabase.auth.signOut();
      });
  } else {
      els.auth.navBtn.innerHTML = '<a href="#" onclick="window.toggleAuthModal()">Connexion</a>';
      els.auth.navCart.style.display = 'none';
  }
}

// Fonction globale pour le onclick du HTML
window.toggleAuthModal = () => {
  const isHidden = els.auth.modal.style.display === 'none' || els.auth.modal.style.display === '';
  els.auth.modal.style.display = isHidden ? 'block' : 'none';
  els.auth.error.textContent = '';
};

// Gérer la soumission du formulaire (Login/Signup)
async function handleAuth(e) {
  e.preventDefault();
  const email = els.auth.email.value;
  const password = els.auth.password.value;
  els.auth.error.textContent = 'Chargement...';

  let data, error;
  if (isLoginMode) {
      ({ data, error } = await supabase.auth.signInWithPassword({ email, password }));
  } else {
      ({ data, error } = await supabase.auth.signUp({ email, password }));
      if (!error && data.user && !data.session) {
          els.auth.error.textContent = "Vérifiez vos courriels !";
          return;
      }
  }

  if (error) els.auth.error.textContent = error.message;
}

async function addToCart(itemData) {
  if (!currentUser) {
      window.toggleAuthModal();
      return;
  }

  try {
      const { error } = await supabase
          .from('panier')
          .insert({
              user_id: currentUser.id,
              item_id: itemData.id, // ID unique de l'aubaine dans la DB
              quantity: 1
          });

      if (error) throw error;
      
      alert(`"${itemData.name}" ajouté au panier !`);
  } catch (error) {
      console.error('Erreur panier:', error);
      alert("Erreur lors de l'ajout au panier");
  }
}


// Récupération des données Supabase
async function fetchItems() {
    try {
        // Reset UI state
        els.loading.style.display = 'block';
        els.errorMsg.innerHTML = '';

        const { data, error } = await supabase
            .rpc('get_items_with_history');

        if (error) throw error;

        // Mise à jour du State
        allItems = data || [];
        filteredItems = data || [];

        // Mise à jour de l'UI
        populateFilters();
        displayItems(filteredItems);
        
    } catch (error) {
        console.error('Erreur chargement:', error);
        els.errorMsg.innerHTML = `<div class="error">Erreur: ${error.message}</div>`;
    } finally {
        // Le finally s'exécute toujours (succès ou erreur)
        els.loading.style.display = 'none';
    }
}

// Remplissage des listes déroulantes
function populateFilters() {
    // Extraction des valeurs uniques
    const stores = [...new Set(allItems.map(item => item.store_name))].filter(Boolean).sort();
    const categories = [...new Set(allItems.map(item => item.categorie))].filter(Boolean).sort();

    // Helper pour créer les options (évite la répétition de code)
    const addOptions = (selectElement, values) => {
        // On vide d'abord (sauf la première option "Tous")
        selectElement.innerHTML = '<option value="">Tous</option>'; 
        
        values.forEach(val => {
            const option = document.createElement('option');
            option.value = val;
            option.textContent = val;
            selectElement.appendChild(option);
        });
    };

    addOptions(els.filters.store, stores);
    addOptions(els.filters.category, categories);
}

// Logique de filtrage
function filterItems() {
    const criteria = {
        store: els.filters.store.value.toLowerCase(),
        category: els.filters.category.value.toLowerCase(),
        brand: els.filters.brand.value.toLowerCase()
    };

    filteredItems = allItems.filter(item => {
        const matchStore = !criteria.store || (item.store_name?.toLowerCase() === criteria.store);
        const matchCategory = !criteria.category || (item.categorie?.toLowerCase() === criteria.category);
        // Utilisation du Optional Chaining (?.) pour éviter les crashs si null
        const matchBrand = !criteria.brand || (item.brand?.toLowerCase().includes(criteria.brand));
        
        return matchStore && matchCategory && matchBrand;
    });

    displayItems(filteredItems);
}

// 1. Fonction utilitaire pour regrouper les items par nom
function groupItems(items) {
  const groups = {};

  items.forEach(item => {
      const key = (item.item || 'Sans nom').trim();

      if (!groups[key]) {
          groups[key] = {
              name: key,
              category: item.categorie,
              brand: item.brand,
              offers: []
          };
      }

      groups[key].offers.push({
        id: item.id, // <--- AJOUT IMPORTANT : L'ID UNIQUE DE LA LIGNE
        name: key,   // <--- AJOUT : Pour l'affichage dans l'alerte
        store: item.store_name,
        price: item.unit_price,
        minHistory: item.min_price_52w, 
        maxHistory: item.max_price_52w,
        unit: item.unit,
        quantity: item.quantity,
        date: item.date
    });
  });

  return Object.values(groups);
}

// 2. La fonction d'affichage mise à jour
// 2. La fonction d'affichage mise à jour
function displayItems(items) {
  els.container.innerHTML = '';

  if (items.length === 0) {
      const msg = document.createElement('p');
      msg.textContent = 'Aucune aubaine trouvée.';
      msg.style.textAlign = 'center';
      msg.style.color = 'var(--color-text-secondary)';
      msg.style.gridColumn = '1/-1';
      els.container.appendChild(msg);
      return;
  }

  const groupedItems = groupItems(items);
  const fragment = document.createDocumentFragment();

  groupedItems.forEach(product => {
      // --- A. Carte Principale ---
      const card = document.createElement('div');
      card.className = 'item-card';

      // --- B. Header (Nom + Catégorie) ---
      const header = document.createElement('div');
      header.className = 'item-header';

      const nameDiv = document.createElement('div');
      nameDiv.className = 'item-name';
      nameDiv.textContent = product.name;
      header.appendChild(nameDiv);

      if (product.category) {
          const catDiv = document.createElement('div');
          catDiv.className = 'item-category';
          catDiv.textContent = product.category;
          header.appendChild(catDiv);
      }
      card.appendChild(header);

      // --- C. Détails (Marque) ---
      if (product.brand) {
          const brandDiv = document.createElement('div');
          brandDiv.className = 'item-details';
          brandDiv.style.marginBottom = '10px';
          brandDiv.style.fontSize = '0.9em';
          brandDiv.style.color = '#666';
          brandDiv.textContent = `Marque: ${product.brand}`;
          card.appendChild(brandDiv);
      }

      // --- D. Liste des Prix ---
      const pricesContainer = document.createElement('div');
      pricesContainer.className = 'prices-container';
      pricesContainer.style.marginTop = '10px';
      pricesContainer.style.borderTop = '1px solid #444';

      // 1. Tri et meilleur prix
      product.offers.sort((a, b) => a.price - b.price);
      const bestPrice = product.offers[0]?.price;

      product.offers.forEach(offer => {
          const priceRow = document.createElement('div');
          priceRow.className = 'price-row';
          priceRow.style.display = 'flex';
          priceRow.style.justifyContent = 'space-between';
          priceRow.style.alignItems = 'center';
          priceRow.style.padding = '8px 0';
          priceRow.style.borderBottom = '1px solid #333';

          // --- 1. GAUCHE : Bouton + Magasin ---
          const leftDiv = document.createElement('div');
          leftDiv.style.display = 'flex';
          leftDiv.style.alignItems = 'center';
          leftDiv.style.gap = '10px';

          // Bouton Ajouter (+)
          const addBtn = document.createElement('button');
          addBtn.textContent = '+';
          addBtn.style.cursor = 'pointer';
          addBtn.style.padding = '2px 8px';
          addBtn.style.backgroundColor = '#2ecc71'; // Vert
          addBtn.style.border = 'none';
          addBtn.style.color = 'white';
          addBtn.style.borderRadius = '4px';
          addBtn.style.fontWeight = 'bold';
          addBtn.title = "Ajouter au panier";
          
          // Action au clic
          addBtn.onclick = () => addToCart(offer);

          const storeSpan = document.createElement('span');
          storeSpan.textContent = offer.store || 'Inconnu';
          storeSpan.style.color = '#ccc';
          storeSpan.style.fontSize = '0.95em';

          leftDiv.appendChild(addBtn);
          leftDiv.appendChild(storeSpan);

          // --- 2. DROITE : Prix + Stats (C'est ici qu'il manquait la définition) ---
          const rightDiv = document.createElement('div'); // <--- DÉFINITION DE rightDiv
          rightDiv.style.textAlign = 'right';

          // A. Le Prix Actuel
          const currentPriceDiv = document.createElement('div');
          currentPriceDiv.textContent = offer.price ? `${offer.price.toFixed(2)} $` : 'N/A';
          
          if (offer.price === bestPrice) {
              currentPriceDiv.style.color = '#2ecc71'; // Vert
              currentPriceDiv.style.fontWeight = 'bold';
              currentPriceDiv.style.fontSize = '1.1em';
          } else {
              currentPriceDiv.style.color = '#fff'; // Blanc
          }

          // B. Les Stats Historiques
          const statsDiv = document.createElement('div');
          statsDiv.style.fontSize = '0.75em';
          statsDiv.style.color = '#888';
          statsDiv.style.marginTop = '2px';

          if (offer.minHistory && offer.maxHistory) {
              const isAllTimeLow = offer.price <= offer.minHistory;
              if (isAllTimeLow) {
                  statsDiv.innerHTML = `<span style="color: #e67e22;">★ Plus bas 52 sem.</span>`;
              } else {
                  statsDiv.textContent = `Min: ${offer.minHistory.toFixed(2)}$ - Max: ${offer.maxHistory.toFixed(2)}$`;
              }
          }

          rightDiv.appendChild(currentPriceDiv);
          rightDiv.appendChild(statsDiv);

          // --- 3. Assemblage final de la ligne ---
          priceRow.appendChild(leftDiv);
          priceRow.appendChild(rightDiv); // Maintenant rightDiv existe !
          
          pricesContainer.appendChild(priceRow);
      });

      card.appendChild(pricesContainer);
      fragment.appendChild(card);
  });

  els.container.appendChild(fragment);
}

/* ==========================================
   LOGIQUE PANIER (CRUD)
   ========================================== */

// A. Charger le panier depuis la VUE Supabase
async function loadCart() {
  if (!currentUser) return;
  
  els.cart.container.innerHTML = '<p>Chargement du panier...</p>';

  // On appelle la vue créée en SQL
  const { data, error } = await supabase
      .from('details_panier') 
      .select('*')
      .eq('user_id', currentUser.id)
      .order('name');

  if (error) {
      console.error('Erreur panier:', error);
      els.cart.container.innerHTML = '<p class="error">Impossible de charger le panier.</p>';
      return;
  }

  renderCart(data);
}

// B. Afficher le panier (HTML)
function renderCart(items) {
  els.cart.container.innerHTML = '';
  let total = 0;

  if (items.length === 0) {
      els.cart.container.innerHTML = '<p style="text-align:center">Votre panier est vide.</p>';
      els.cart.total.textContent = '0.00 $';
      return;
  }

  items.forEach(item => {
      const lineTotal = item.price * item.quantity;
      total += lineTotal;

      const row = document.createElement('div');
      row.className = 'cart-item';
      row.innerHTML = `
          <div class="cart-item-info">
              <h4>${item.name}</h4>
              <div class="cart-item-store">${item.store}</div>
              <div>${item.price.toFixed(2)} $ / ${item.unit || 'un.'}</div>
          </div>
          <div class="cart-actions">
              <div class="qty-controls">
                  <button class="qty-btn" onclick="updateCartQty(${item.cart_id}, ${item.quantity - 1})">-</button>
                  <span class="qty-display">${item.quantity}</span>
                  <button class="qty-btn" onclick="updateCartQty(${item.cart_id}, ${item.quantity + 1})">+</button>
              </div>
              <div style="font-weight:bold; min-width: 60px; text-align:right;">
                  ${lineTotal.toFixed(2)} $
              </div>
              <button class="delete-btn" onclick="deleteCartItem(${item.cart_id})" title="Supprimer">🗑️</button>
          </div>
      `;
      els.cart.container.appendChild(row);
  });

  els.cart.total.textContent = total.toFixed(2) + ' $';
}

// C. Mettre à jour la quantité
window.updateCartQty = async (cartId, newQty) => {
  if (newQty < 1) return; // Empêcher 0 ou négatif (ou déclencher suppression si vous préférez)

  const { error } = await supabase
      .from('panier')
      .update({ quantity: newQty })
      .eq('id', cartId);

  if (error) console.error('Erreur update:', error);
  else loadCart(); // Recharger pour voir le changement
};

// D. Supprimer un article
window.deleteCartItem = async (cartId) => {
  if(!confirm("Supprimer cet article ?")) return;

  const { error } = await supabase
      .from('panier')
      .delete()
      .eq('id', cartId);

  if (error) console.error('Erreur delete:', error);
  else loadCart();
};

/* ==========================================
   NAVIGATION & UI
   ========================================== */
   window.showCart = async () => {
    // 1. Cacher l'accueil
    els.container.style.display = 'none'; 
    if(els.cart.filters) els.cart.filters.style.display = 'none';
    
    // 2. Montrer le panier
    els.cart.section.style.display = 'block';
    
    // 3. Charger les données
    await loadCart();
};

window.showHome = () => {
    els.cart.section.style.display = 'none';
    els.container.style.display = 'grid'; // ou 'block' selon votre CSS
    if(els.cart.filters) els.cart.filters.style.display = 'flex';
};

/* ==========================================
   4. INITIALISATION (Point d'entrée)
   ========================================== */
   async function init() {
    // 1. Initialiser Auth
    const { data: { session } } = await supabase.auth.getSession();
    updateAuthUI(session);

    supabase.auth.onAuthStateChange((event, session) => {
        updateAuthUI(session);
    });

    // 2. Écouteurs d'événements existants
    els.filters.store.addEventListener('change', filterItems);
    els.filters.category.addEventListener('change', filterItems);
    els.filters.brand.addEventListener('input', filterItems);

    // 3. Écouteurs Auth
    els.auth.form.addEventListener('submit', handleAuth);
    
    els.auth.switchBtn.addEventListener('click', (e) => {
        e.preventDefault();
        isLoginMode = !isLoginMode;
        els.auth.title.textContent = isLoginMode ? 'Connexion' : 'Créer un compte';
        els.auth.submitBtn.textContent = isLoginMode ? 'Se connecter' : "S'inscrire";
        els.auth.switchText.textContent = isLoginMode ? 'Pas de compte ?' : 'Déjà un compte ?';
        els.auth.switchBtn.textContent = isLoginMode ? 'Créer un compte' : 'Se connecter';
        els.auth.error.textContent = '';
    });

    // MODIFICATION ICI : Écouteur sur le bouton Panier du menu
    const cartLink = document.querySelector('a[href="#panier"]');
    if(cartLink) {
        cartLink.addEventListener('click', (e) => {
            e.preventDefault(); // Empêche le changement d'URL #panier
            showCart();
        });
    }
    
    // Gérer aussi le bouton "Accueil" du menu pour revenir
    const homeLink = document.querySelector('a[href="#accueil"]');
    if(homeLink) {
        homeLink.addEventListener('click', (e) => {
            // e.preventDefault(); // Optionnel si vous voulez garder le scroll
            showHome();
        });
    }

    // 4. Charger les items
    fetchItems();
}

document.addEventListener('DOMContentLoaded', init);