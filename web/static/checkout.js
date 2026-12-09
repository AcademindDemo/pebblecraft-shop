const form = document.querySelector("form.checkout");
const card = PebblecraftPay.mountCard("#card-element");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  form.card_token.value = await card.tokenize();
  form.submit();
});
