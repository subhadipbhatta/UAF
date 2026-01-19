"""
HTTPBin Forms Page - Page Object for UI Actions
Follows framework pattern: BasePagePlaywright with locator definitions
"""
from collab.ui.base.base_page_playwright import BasePagePlaywright


class HTTPBinFormsPage(BasePagePlaywright):
    """
    Page Object for HTTPBin Pizza Order Form (/forms/post)
    Provides actions for form interaction.
    """
    
    # Locator definitions: "locator_type|locator_value"
    tb_customer_name = "name|custname"
    tb_telephone = "name|custtel"
    tb_email = "name|custemail"
    
    # Size radio buttons
    rb_size_small = "css_selector|input[name='size'][value='small']"
    rb_size_medium = "css_selector|input[name='size'][value='medium']"
    rb_size_large = "css_selector|input[name='size'][value='large']"
    
    # Topping checkboxes
    cb_topping_bacon = "css_selector|input[name='topping'][value='bacon']"
    cb_topping_cheese = "css_selector|input[name='topping'][value='cheese']"
    cb_topping_onion = "css_selector|input[name='topping'][value='onion']"
    cb_topping_mushroom = "css_selector|input[name='topping'][value='mushroom']"
    
    # Other fields
    tb_delivery_time = "name|delivery"
    ta_delivery_instructions = "name|comments"
    btn_submit_order = "css_selector|button:has-text('Submit order')"
    lb_page_title = "css_selector|h1"
    
    def __init__(self, page):
        super(HTTPBinFormsPage, self).__init__(page)
    
    # ===== Customer Name Field =====
    def input_customer_name(self, text):
        """Enter customer name."""
        self.do.input_text(self.tb_customer_name, text)
        return self
    
    def get_customer_name(self):
        """Get customer name value."""
        return self.do.get_value(self.tb_customer_name)
    
    def clear_customer_name(self):
        """Clear customer name field."""
        self.do.clear_value(self.tb_customer_name)
        return self
    
    # ===== Telephone Field =====
    def input_telephone(self, text):
        """Enter telephone number."""
        self.do.input_text(self.tb_telephone, text)
        return self
    
    def get_telephone(self):
        """Get telephone value."""
        return self.do.get_value(self.tb_telephone)
    
    # ===== Email Field =====
    def input_email(self, text):
        """Enter email address."""
        self.do.input_text(self.tb_email, text)
        return self
    
    def get_email(self):
        """Get email value."""
        return self.do.get_value(self.tb_email)
    
    # ===== Size Radio Buttons =====
    def select_size_small(self):
        """Select small pizza size."""
        self.do.click(self.rb_size_small)
        return self
    
    def select_size_medium(self):
        """Select medium pizza size."""
        self.do.click(self.rb_size_medium)
        return self
    
    def select_size_large(self):
        """Select large pizza size."""
        self.do.click(self.rb_size_large)
        return self
    
    def select_size(self, size: str):
        """Select pizza size by name (small, medium, large)."""
        size_map = {
            'small': self.rb_size_small,
            'medium': self.rb_size_medium,
            'large': self.rb_size_large
        }
        locator = size_map.get(size.lower())
        if locator:
            self.do.click(locator)
        return self
    
    # ===== Topping Checkboxes =====
    def check_topping_bacon(self):
        """Check bacon topping."""
        self.do.click(self.cb_topping_bacon)
        return self
    
    def check_topping_cheese(self):
        """Check cheese topping."""
        self.do.click(self.cb_topping_cheese)
        return self
    
    def check_topping_onion(self):
        """Check onion topping."""
        self.do.click(self.cb_topping_onion)
        return self
    
    def check_topping_mushroom(self):
        """Check mushroom topping."""
        self.do.click(self.cb_topping_mushroom)
        return self
    
    def check_topping(self, topping: str):
        """Check topping by name."""
        topping_map = {
            'bacon': self.cb_topping_bacon,
            'cheese': self.cb_topping_cheese,
            'onion': self.cb_topping_onion,
            'mushroom': self.cb_topping_mushroom
        }
        locator = topping_map.get(topping.lower())
        if locator:
            self.do.click(locator)
        return self
    
    def check_toppings(self, *toppings):
        """Check multiple toppings."""
        for topping in toppings:
            self.check_topping(topping)
        return self
    
    # ===== Delivery Fields =====
    def input_delivery_time(self, time_value):
        """Enter delivery time."""
        self.do.input_text(self.tb_delivery_time, time_value)
        return self
    
    def input_delivery_instructions(self, instructions):
        """Enter delivery instructions."""
        self.do.input_text(self.ta_delivery_instructions, instructions)
        return self
    
    # ===== Submit Button =====
    def click_submit_order(self):
        """Click submit order button."""
        self.do.click(self.btn_submit_order)
        return self
    
    def submit_order_with_navigation(self):
        """Click submit and wait for navigation."""
        with self.page.expect_navigation():
            self.do.click(self.btn_submit_order)
        return self
    
    # ===== Page Title =====
    def get_page_title_text(self):
        """Get page title text."""
        return self.do.get_text(self.lb_page_title)
    
    # ===== Fluent Methods for Complete Form Fill =====
    def fill_pizza_order(self, customer_name: str, size: str, toppings: list,
                         telephone: str = None, email: str = None,
                         delivery_time: str = None, instructions: str = None):
        """
        Fill complete pizza order form.
        
        Args:
            customer_name: Customer name (required)
            size: Pizza size - small, medium, large (required)
            toppings: List of toppings (required)
            telephone: Phone number (optional)
            email: Email address (optional)
            delivery_time: Preferred delivery time (optional)
            instructions: Delivery instructions (optional)
        
        Returns:
            self for method chaining
        """
        self.input_customer_name(customer_name)
        
        if telephone:
            self.input_telephone(telephone)
        
        if email:
            self.input_email(email)
        
        self.select_size(size)
        
        for topping in toppings:
            self.check_topping(topping)
        
        if delivery_time:
            self.input_delivery_time(delivery_time)
        
        if instructions:
            self.input_delivery_instructions(instructions)
        
        return self
