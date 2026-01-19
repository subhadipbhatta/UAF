"""
HTTPBin Forms Page Verification - Page Object for UI Verifications
Follows framework pattern: Extends action class with verification methods
"""
from projects.project_playwright_bdd.pageobjects.pw_actions.HTTPBinFormsPage import HTTPBinFormsPage


class HTTPBinFormsPageVerification(HTTPBinFormsPage):
    """
    Verification methods for HTTPBin Pizza Order Form.
    Extends HTTPBinFormsPage with assertion capabilities.
    """
    
    def __init__(self, page):
        super(HTTPBinFormsPageVerification, self).__init__(page)
    
    # ===== Customer Name Field Verifications =====
    def is_present_customer_name_field(self):
        """Verify customer name field is present."""
        return self.verify.is_present(self.tb_customer_name)
    
    def is_value_customer_name(self, expected_value):
        """Verify customer name field value."""
        return self.verify.is_value(self.tb_customer_name, expected_value)
    
    # ===== Telephone Field Verifications =====
    def is_present_telephone_field(self):
        """Verify telephone field is present."""
        return self.verify.is_present(self.tb_telephone)
    
    # ===== Email Field Verifications =====
    def is_present_email_field(self):
        """Verify email field is present."""
        return self.verify.is_present(self.tb_email)
    
    # ===== Size Radio Button Verifications =====
    def is_present_size_small(self):
        """Verify small size option is present."""
        return self.verify.is_present(self.rb_size_small)
    
    def is_present_size_medium(self):
        """Verify medium size option is present."""
        return self.verify.is_present(self.rb_size_medium)
    
    def is_present_size_large(self):
        """Verify large size option is present."""
        return self.verify.is_present(self.rb_size_large)
    
    # ===== Topping Checkbox Verifications =====
    def is_present_topping_bacon(self):
        """Verify bacon topping option is present."""
        return self.verify.is_present(self.cb_topping_bacon)
    
    def is_present_topping_cheese(self):
        """Verify cheese topping option is present."""
        return self.verify.is_present(self.cb_topping_cheese)
    
    def is_present_topping_onion(self):
        """Verify onion topping option is present."""
        return self.verify.is_present(self.cb_topping_onion)
    
    def is_present_topping_mushroom(self):
        """Verify mushroom topping option is present."""
        return self.verify.is_present(self.cb_topping_mushroom)
    
    # ===== Submit Button Verifications =====
    def is_present_submit_button(self):
        """Verify submit button is present."""
        return self.verify.is_present(self.btn_submit_order)
    
    def is_text_submit_button(self, expected_text):
        """Verify submit button text."""
        return self.verify.is_text(self.btn_submit_order, expected_text)
    
    # ===== Page Title Verifications =====
    def is_present_page_title(self):
        """Verify page title is present."""
        return self.verify.is_present(self.lb_page_title)
    
    def is_text_page_title(self, expected_text):
        """Verify page title text."""
        return self.verify.is_text(self.lb_page_title, expected_text)
    
    # ===== Form Validation =====
    def verify_form_loaded(self):
        """Verify all form elements are loaded."""
        return (self.is_present_customer_name_field() and
                self.is_present_size_small() and
                self.is_present_submit_button())
