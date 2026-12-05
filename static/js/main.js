

const sendBtn = document.getElementById("CheckoutButton");
const statusText = document.getElementById("modalStatus");
if (CheckoutButton) {
  sendBtn.addEventListener("click", () => {
    statusText.textContent = "form submitted";
  });
}
