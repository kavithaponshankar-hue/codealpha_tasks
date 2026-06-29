// Auto-hide flash messages

setTimeout(function(){

    let alerts = document.querySelectorAll(".alert");

    alerts.forEach(function(alert){

        alert.style.transition = "0.5s";
        alert.style.opacity = "0";

        setTimeout(function(){

            alert.remove();

        },500);

    });

},3000);


// Trim whitespace from input fields

document.addEventListener("DOMContentLoaded",function(){

    let inputs=document.querySelectorAll("input");

    inputs.forEach(function(input){

        input.addEventListener("blur",function(){

            this.value=this.value.trim();

        });

    });

});


// Password validation

document.addEventListener("DOMContentLoaded",function(){

    const password=document.querySelector('input[name="password"]');

    if(password){

        password.addEventListener("input",function(){

            if(this.value.length<6){

                this.setCustomValidity(
                    "Password must be at least 6 characters."
                );

            }else{

                this.setCustomValidity("");

            }

        });

    }

});