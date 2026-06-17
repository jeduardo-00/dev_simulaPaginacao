document.addEventListener(
    "DOMContentLoaded",
    () => {

        const form =
            document.querySelector(
                "form"
            );

        if (!form) return;

        form.addEventListener(
            "submit",
            function(e){

                const pagina =
                    parseInt(
                        document.querySelector(
                            '[name="pagina"]'
                        ).value
                    );

                const offset =
                    parseInt(
                        document.querySelector(
                            '[name="offset"]'
                        ).value
                    );

                if (
                    pagina < 0 ||
                    offset < 0
                ){
                    alert(
                        "Valores inválidos."
                    );

                    e.preventDefault();
                }

            }
        );

    }
);