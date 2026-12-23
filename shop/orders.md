---
sidebar_position: 3
---

# Orders

Open **Shop → Orders** and expand the test order. Compare each line with
the cart, including the quantity, price, discount and shipping. Confirm
that the payment has arrived before marking an order as paid.

![Orders with number, customer, status and total.](/screens/Shop-orders.png)

Check the delivery address and tracking details before changing the order
status.

![An order opened for editing with status and tracking number.](/screens/Shop-order-edit.png)

Paid, shipped, cancelled and refunded orders inform the customer by
email. Use test data and a local mail sink when rehearsing the workflow.
Cancelling or refunding an order returns the items to stock and the amount of
a used gift voucher to its balance. See also [Reservations](reservations.md).

**Check payment** marks an order whose online payment does not match, for example
because of another amount. Compare it with the payment service first.

A shop with [several locations](locations.md) shows the location of each order and filters by it.

## Invoice

The order email carries the invoice as PDF when **Shop → Company** has an address.
With a Swiss IBAN, invoices in CHF and EUR include the QR payment part. Enter the
normal IBAN of the account. A QR-IBAN is not supported.

## Returns

Customers request a return on the page of their order, within 30 days unless the
administrator sets another period. They open it with the link in the email.
Under **Shop → Returns**, choose the next status and add a message.
Each new status is sent to the customer. A return does not refund money: pay it
back, then set the order to **Refunded**.

![Return requests with order, reason and status.](/screens/Shop-returns.png)

[Shop overview](guide.md)
