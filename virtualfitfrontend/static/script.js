// VIEW PRODUCT
function viewProduct(img, name, price, desc) {

    document.getElementById("popup").style.display = "flex";

    document.getElementById("pImg").src = "/static/" + img;

    document.getElementById("pName").innerText = name;

    document.getElementById("pPrice").innerText = "Rs " + price;

    document.getElementById("pDesc").innerText = desc;

    document.getElementById("tryBtn").onclick = function () {

        window.location.href =
            "/tryon?img=" + encodeURIComponent(img);
    };
}


// CLOSE POPUP
function closePopup() {

    document.getElementById("popup").style.display = "none";
}


// TRY PAGE
function goTry(img) {

    window.location.href =
        "/tryon?img=" + encodeURIComponent(img);
}


// CHATBOT
function toggleChat() {

    let box = document.getElementById("chatbot-box");

    if (box.style.display === "flex") {
        box.style.display = "none";
    }
    else {
        box.style.display = "flex";
    }
}


// SEND MESSAGE
function sendMessage() {

    let input = document.getElementById("chat-input");

    let chatBody = document.getElementById("chat-body");

    if (input.value.trim() !== "") {

        let msg = document.createElement("p");

        msg.innerText = "You: " + input.value;

        chatBody.appendChild(msg);

        input.value = "";

        chatBody.scrollTop = chatBody.scrollHeight;
    }
}


// ENTER SUPPORT
document.addEventListener("DOMContentLoaded", function () {

    let input = document.getElementById("chat-input");

    if (input) {

        input.addEventListener("keypress", function(e) {

            if (e.key === "Enter") {

                e.preventDefault();

                sendMessage();
            }

        });

    }

});

window.addEventListener("scroll", function () {
    const header = document.querySelector("header");

    if (window.scrollY > 50) {
        header.classList.add("scrolled");
    } else {
        header.classList.remove("scrolled");
    }
});