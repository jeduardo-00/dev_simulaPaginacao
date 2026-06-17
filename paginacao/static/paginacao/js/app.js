document.addEventListener('DOMContentLoaded', () => {

    const form = document.querySelector('form');

    form.addEventListener('submit', (e) => {

        const logica =
            document.querySelector(
                '#id_memoria_logica'
            ).value;

        const fisica =
            document.querySelector(
                '#id_memoria_fisica'
            ).value;

        const pagina =
            document.querySelector(
                '#id_tamanho_pagina'
            ).value;

        if(
            logica <= 0 ||
            fisica <= 0 ||
            pagina <= 0
        ){

            alert(
                'Todos os valores devem ser maiores que zero.'
            );

            e.preventDefault();
        }

    });

});