const phoneBtn = document.getElementById("showPhoneBtn");
const phoneText = document.getElementById("phoneText");

if (phoneBtn) {
  phoneBtn.addEventListener("click", () => {
    phoneText.textContent = "Phone: +20 100 555 1234";
  });
}
