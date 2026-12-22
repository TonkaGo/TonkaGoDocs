---
sidebar_position: 8
---

# Payments and currencies

Open **Shop → Payments**. Check the display name, active state and
eligible customer group. Customers can choose invoice, prepayment, payment
on pickup or instalments. An active entry applies as soon as you save it.

## Card and TWINT

Both need a contract with a payment service. A developer
[connects the service](https://github.com/TonkaGo/TonkaGoShop/blob/main/docs/payment.md) first. Until then, the
page shows **Not connected** and the checkout does not offer them. Orders without
a payment are cancelled after 24 hours.

## Currencies

Under **Currencies**, verify the source and destination currencies and the
exchange rate. Use a simple price to check the conversion direction.
Compare the displayed amount with the saved order before you open the shop.

## Taxes

Under **Taxes**, check the standard and reduced rate for each country.
The cart, order, email and invoice show the tax included in the price.

[Shop overview](guide.md)
