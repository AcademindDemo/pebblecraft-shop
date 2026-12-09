const form = document.querySelector("form.checkout");
const giftWrap = form.querySelector("#gift-wrap");
const giftMessage = form.querySelector("#gift-message-field");
giftWrap.addEventListener("change", () => {
  giftMessage.hidden = !giftWrap.checked;
});

const card =PebblecraftPay.mountCard("#card-element");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  form.card_token.value = await card.tokenize();
  form.submit();
});
