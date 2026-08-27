document.addEventListener("DOMContentLoaded", function () {

    const button = document.getElementById("checkButton");

    const newsInput = document.getElementById("newsText");

    const result = document.getElementById("result");

    const resultIcon = document.getElementById("resultIcon");

    const resultTitle = document.getElementById("resultTitle");

    const resultMessage = document.getElementById("resultMessage");

    const confidence = document.getElementById("confidence");


    button.addEventListener("click", function () {

        const news = newsInput.value.trim();


        if (news.length === 0) {

            alert("Please enter a news article.");

            newsInput.focus();

            return;
        }


        /*
         * Temporary frontend demo.
         * Later Flask backend will be connected here.
         */

        const randomNumber = Math.random();


        result.classList.remove("hidden");


        if (randomNumber >= 0.5) {

            resultIcon.textContent = "❌";

            resultTitle.textContent = "Fake News";

            resultTitle.style.color = "#dc2626";

            resultMessage.textContent =
                "The news may be fake according to the AI model.";

            confidence.textContent = "92%";

            result.style.borderColor = "#ef4444";

        } else {

            resultIcon.textContent = "✅";

            resultTitle.textContent = "Real News";

            resultTitle.style.color = "#16a34a";

            resultMessage.textContent =
                "The news appears to be real according to the AI model.";

            confidence.textContent = "89%";

            result.style.borderColor = "#22c55e";
        }

    });

});