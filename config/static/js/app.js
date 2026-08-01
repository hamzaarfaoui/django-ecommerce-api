$(document).ready(function() {
    let debounceTimer;

    function fetchFilteredBooks(page = 1) {
        // 1. Récupération des données du formulaire sous forme de tableau/champs
        let formData = $('#search-form').serializeArray();

        // 2. Ajout du paramètre 'page' dans le payload
        formData.push({ name: 'page', value: page });

        $.ajax({
            url: window.location.pathname,
            type: 'GET',
            data: formData,
            headers: { 'X-Requested-With': 'XMLHttpRequest' },
            success: function(response) {
                $('#books-container').html(response);
            },
            error: function(xhr, status, error) {
                console.error("Erreur AJAX :", error);
            }
        });
    }

    // Déclencheur sur la saisie du texte (avec Debounce de 300ms)
    $('#search-form').on('keyup input', 'input[type="text"], input[type="number"]', function() {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(fetchFilteredBooks, 300);
    });

    // Déclencheur immédiat sur la sélection de la catégorie
    $('#search-form').on('change', 'select', function() {
        fetchFilteredBooks();
    });

    // Reset du formulaire
    $('#btn-reset').on('click', function() {
        setTimeout(function() {
            fetchFilteredBooks();
        }, 10);
    });

    // Écoute des clics sur la pagination dynamique
    $('#books-container').on('click', '.page-click', function(e) {
        e.preventDefault();
        const pageNum = $(this).data('page');
        
        // Injecter la page dans les paramètres et relancer fetchFilteredBooks
        fetchFilteredBooks(pageNum);
    });
});