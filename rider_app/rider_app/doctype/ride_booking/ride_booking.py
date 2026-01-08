# Copyright (c) 2026, SAGE and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class RideBooking(Document):
	def validate(self):
		cost_initial=self.price_per_km*self.estimated_km
		for item in self.add_ons:
			cost_initial+=item.amount
		self.total_amount=cost_initial