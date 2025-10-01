username_input_locator = "user-name"                # Username input ID (SauceDemo tek input olarak email yerine username)
password_input_locator = "password"              # Password input ID
login_button_locator = "login-button"            # Login button ID

# Inventory locators
inventory_list_locator = ".inventory_list"       # Inventory container CSS
inventory_item_locator = "inventory_item"        # Inventory item CLASS_NAME
inventory_item_name_locator = "item_4_title_link"  # ID
inventory_item_name_locator_in_cart = "inventory_item_name"  #CLASS_NAME

#error message locators
error_message_locator = "h3[data-test='error']"   #css selector


# Cart locators
shopping_cart_badge_locator = "shopping_cart_badge"  # CLASS_NAME
add_to_cart_backpack_locator = "add-to-cart-sauce-labs-backpack"  # ID
shopping_cart_link_locator = "shopping_cart_link"  # CLASS_NAME
cart_item_locator = '[data-test="inventory-item"]'# CLASS_NAME


checkout_button_locator = "checkout" #ID


#locators for checkout process
firstname_input_locator = "first-name" #ID
lastname_input_locator = "last-name" #ID
postalcode_input_locator = "postal-code" #ID
continue_button_locator = "continue"  #ID
finish_button = "finish"  #ID
payment_info_locator = '//*[@id="checkout_summary_container"]/div/div[2]/div[1]'
#'[data-test="payment-info-label"]'
shipping_info_locator = '[data-test="shipping-info-label"]'
price_info_locator = '[data-test="total-info-label"]'
order_confirmation_message_locator = "complete-header" # CLASS_NAME
