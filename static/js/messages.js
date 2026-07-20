document.addEventListener("DOMContentLoaded", function () {

    document.querySelectorAll(".custom-alert").forEach(function (alert) {

        setTimeout(function () {

            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);

            bsAlert.close();

        }, 5000);

    });

});