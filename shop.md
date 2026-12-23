---
sidebar_position: 1
title: Shop overview
---

# Shop

The [Shop bundle](https://github.com/TonkaGo/TonkaGoShop) adds a catalog, cart, checkout, customer account, orders and rental to a
TonkaGo website. Open **Shop** in Studio and choose a section.

![The shop overview in Studio with open orders, sales and stock.](/screens/Shop-overview.png)

- [What you can build](what-you-can-build.md) shows examples from variants to trade prices.
- [Features on and off](features.md) fits the shop to your size, from a few products to several branches.
- [Several locations](locations.md) gives each branch its own stock and delivery area.
- [What customers see](storefront.md) goes through every shop page.
- [Build your own layout](custom-layout.md) has examples with bricks, colours and templates.
- [Build the whole shop yourself](build-your-shop.md) replaces every page from the product to the order, with your own templates and template controllers.

## Install

1. A developer adds the bundle to the project and rebuilds it. See the [installation guide](https://github.com/TonkaGo/TonkaGoShop/blob/main/README.md).
2. For a shop outside Switzerland, set the [country and currency](payments.md#country-and-currency-of-the-shop) first.
3. Open **Shop → Setup** as an administrator and choose **Install**. This creates the classes, folders, shop pages and mail documents in every language of the website, with standard payment, shipping and tax settings. Existing content stays as it is.
4. Enter your address under **Shop → Company**. Invoices are then available as PDF.
5. Open **Shop → Features** and switch off [what you do not need](features.md).
6. Add products and publish them.

The catalog appears in the navigation of the website. Its place follows the page tree in Studio.

## Uninstall

**Shop → Setup → Remove pages** deletes only the shop pages and mail documents.
Products, orders, customers, classes and bricks stay. Delete them yourself if you
no longer need them, and check first how long you have to keep the orders.
Then a developer removes the bundle from the project.

## Set up a test purchase

1. Confirm the site and store with the administrator. Use a test store with external payments and mail delivery disabled.
2. [Check products](products.md) and confirm the published price on the storefront.
3. [Configure shipping](shipping.md) and [review payment options](payments.md) for the test destination.
4. [Check discounts](discounts.md) and compare the cart total before and after applying a code.
5. Use a fictional [customer](customers.md). Review the resulting [order](orders.md) and any [reservation](reservations.md).

Grant shop administration only to trusted operators. Check access with a
restricted account before inviting editors. Keep product editing separate
from order and customer access. Developers start with
[Build the whole shop yourself](build-your-shop.md) and find all values in the [template contracts](https://github.com/TonkaGo/TonkaGoShop/blob/main/docs/contracts.md).
